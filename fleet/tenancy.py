import uuid
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Organization, OrganizationMembership, NavigationItem

ALL_MODULES = {
    "vehicle", "driver", "inspection", "defect", "maintenance",
    "workorder", "journey", "customer", "order", "fuel", "item", "movement", "reports", "procurement",
    "workshop"
}


def is_admin_user(user):
    return bool(user and user.is_authenticated and (user.is_superuser or user.is_staff))


class TenantLoginView(LoginView):
    template_name = "registration/login.html"

    def _client_ip(self):
        return self.request.META.get("REMOTE_ADDR", "unknown")

    def _rate_key(self):
        username = (self.request.POST.get("username") or "").strip().lower()[:150]
        return f"login-fail:{self._client_ip()}:{username}"

    def post(self, request, *args, **kwargs):
        key = self._rate_key()
        state = cache.get(key, {"count": 0})
        if state.get("count", 0) >= settings.LOGIN_FAILURE_LIMIT:
            response = HttpResponse(
                "Too many failed sign-in attempts. Try again in 15 minutes.",
                status=429,
                content_type="text/plain; charset=utf-8",
            )
            response["Retry-After"] = str(settings.LOGIN_COOLOFF_SECONDS)
            return response
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["organizations"] = Organization.objects.order_by("name")
        return ctx

    def form_invalid(self, form):
        key = self._rate_key()
        state = cache.get(key, {"count": 0})
        state["count"] = state.get("count", 0) + 1
        cache.set(key, state, timeout=settings.LOGIN_COOLOFF_SECONDS)
        return super().form_invalid(form)

    def form_valid(self, form):
        cache.delete(self._rate_key())
        user = form.get_user()
        org_id = (self.request.POST.get("organization") or "").strip()

        if org_id == "all":
            if not user.is_superuser:
                form.add_error(None, "All Organizations is available to superusers only.")
                return self.form_invalid(form)
            response = super().form_valid(form)
            self.request.session.pop("active_org_id", None)
            self.request.session["active_org_name"] = "All Organizations"
            self.request.session["all_organizations"] = True
            return response

        org = Organization.objects.filter(pk=org_id).first() if org_id else None
        if not org:
            form.add_error(None, "Please select an organization to sign into.")
            return self.form_invalid(form)

        if not is_admin_user(user):
            is_member = OrganizationMembership.objects.filter(user=user, organization=org).exists()
            if not is_member:
                form.add_error(None, f"Your account does not have access to {org.name}.")
                return self.form_invalid(form)

        response = super().form_valid(form)
        self.request.session["active_org_id"] = str(org.pk)
        self.request.session["active_org_name"] = org.name
        self.request.session["all_organizations"] = False
        return response


@login_required
def switch_organization(request):
    if request.method != "POST":
        return redirect("dashboard")
    if not is_admin_user(request.user):
        raise PermissionDenied("Only administrator accounts can switch organizations.")

    raw_val = (request.POST.get("organization_id") or request.POST.get("org_id") or "").strip()
    if not raw_val:
        for k, v in request.POST.items():
            if k != "csrfmiddlewaretoken" and v.strip():
                raw_val = v.strip()
                break

    if raw_val.lower() == "all":
        if not request.user.is_superuser:
            raise PermissionDenied("All Organizations is available to superusers only.")
        request.session.pop("active_org_id", None)
        request.session["active_org_name"] = "All Organizations"
        request.session["all_organizations"] = True
        messages.success(request, "Switched active workspace to All Organizations.")
        return redirect("dashboard")

    org = None
    try:
        parsed_uuid = uuid.UUID(raw_val)
        org = Organization.objects.filter(pk=parsed_uuid).first()
    except (ValueError, TypeError):
        if raw_val:
            org = Organization.objects.filter(name__iexact=raw_val).first()

    if not org:
        messages.error(request, "Please select a valid organization.")
        return redirect(request.META.get("HTTP_REFERER") or "dashboard")

    request.session["active_org_id"] = str(org.pk)
    request.session["active_org_name"] = org.name
    request.session["all_organizations"] = False
    messages.success(request, f"Switched active workspace to {org.name}.")
    return redirect(request.META.get("HTTP_REFERER") or "dashboard")



def build_nav_groups(request):
    group_defs = [
        ("assets", "Fleet Assets"),
        ("safety", "Safety & Maintenance"),
        ("operations", "Operations"),
        ("cost", "Cost & Inventory"),
    ]
    allowed = getattr(request, "allowed_modules", set())
    items = list(NavigationItem.objects.filter(is_active=True))
    groups = []
    for g_key, g_title in group_defs:
        visible = [it for it in items if it.group == g_key and (is_admin_user(request.user) or it.module_key in allowed)]
        if visible:
            has_active = any((it.url_path or '').strip() not in ('', '/') and (request.path == it.url_path or request.path.startswith(it.url_path.rstrip('/') + '/')) for it in visible)
            groups.append({"key": g_key, "title": g_title, "items": visible, "has_active": has_active})
    return groups


class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.org = None
        request.is_all_orgs = False
        request.can_switch_org = False
        request.all_orgs = []
        request.allowed_modules = set()
        request.perms = {"can_create": False, "can_edit": False, "can_approve": False, "can_import_export": False}

        if request.user.is_authenticated:
            admin_flag = is_admin_user(request.user)
            request.can_switch_org = admin_flag
            if admin_flag:
                request.all_orgs = list(Organization.objects.order_by("name"))

            # All Organizations is an aggregate, read-oriented workspace reserved
            # for Django superusers. Staff users remain scoped to one organization.
            if request.user.is_superuser:
                request.is_all_orgs = bool(request.session.get("all_organizations", False))
            else:
                request.session.pop("all_organizations", None)

            org_id = request.session.get("active_org_id")
            if org_id and not request.is_all_orgs:
                request.org = Organization.objects.filter(pk=org_id).first()
                if request.org is None:
                    request.session.pop("active_org_id", None)
                    request.session.pop("active_org_name", None)

            mem = None
            if request.org:
                mem = OrganizationMembership.objects.filter(
                    user=request.user, organization=request.org
                ).first()

            if not request.is_all_orgs and (
                not request.org or (not mem and not admin_flag)
            ):
                mem = OrganizationMembership.objects.filter(user=request.user).select_related("organization").first()
                if mem:
                    request.org = mem.organization
                elif admin_flag:
                    request.org = (
                        Organization.objects.filter(name="ApexFleet").first()
                        or Organization.objects.order_by("name").first()
                    )
                if request.org:
                    request.session["active_org_id"] = str(request.org.pk)
                    request.session["active_org_name"] = request.org.name
                    request.session["all_organizations"] = False

            if request.is_all_orgs:
                request.session.pop("active_org_id", None)
                request.session["active_org_name"] = "All Organizations"

            if request.user.is_superuser:
                # A superuser has full control after selecting a single organization.
                # All Organizations remains aggregate/read-only to prevent ambiguous cross-tenant writes.
                request.allowed_modules = set(ALL_MODULES)
                request.perms = {"can_create": True, "can_edit": True, "can_approve": True, "can_import_export": True}
                request.can_switch_org = True
                request.all_orgs = list(Organization.objects.order_by("name"))
            elif admin_flag:
                request.allowed_modules = set(ALL_MODULES)
                request.perms = {"can_create": True, "can_edit": True, "can_approve": True, "can_import_export": True}
            elif mem:
                crole = getattr(mem, "custom_role", None)
                raw = (crole.allowed_modules if crole else mem.allowed_modules or "").strip().lower()
                if not raw or raw == "all":
                    request.allowed_modules = set(ALL_MODULES)
                else:
                    request.allowed_modules = {m.strip() for m in raw.split(",") if m.strip() in ALL_MODULES}
                if crole:
                    request.perms = {
                        "can_create": crole.can_create,
                        "can_edit": crole.can_edit,
                        "can_approve": crole.can_approve,
                        "can_import_export": crole.can_import_export,
                    }
                else:
                    is_mgr = mem.role in {"Admin", "Manager"}
                    request.perms = {"can_create": True, "can_edit": True, "can_approve": is_mgr, "can_import_export": is_mgr}

            request.nav_groups = build_nav_groups(request)
        else:
            request.nav_groups = []

        return self.get_response(request)
