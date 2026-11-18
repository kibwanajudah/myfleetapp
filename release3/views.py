from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import F, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import *
from .models import *


def _org(request):
    if getattr(request, "is_all_orgs", False):
        return None
    org = getattr(request, "org", None)
    if org is None:
        from fleet.models import Organization
        org = Organization.objects.order_by("name").first()
        if org is None:
            raise PermissionDenied("No organization configured.")
    return org


def _require_single_org_write(request, kind="tyres"):
    if getattr(request, "is_all_orgs", False) or getattr(request, "org", None) is None:
        messages.error(request, "All Organizations is read-only. Select one organization before modifying Procurement records.")
        return redirect("release3_records", kind=kind)
    return None


def _can(request, action="view"):
    if request.user.is_superuser or request.user.is_staff:
        return True
    perms = getattr(request, "perms", {})
    return action == "view" or bool(perms.get({"create": "can_create", "edit": "can_edit", "approve": "can_approve"}.get(action, "can_edit")))


@login_required
def dashboard(request):
    org = _org(request)
    today = timezone.localdate()
    soon = today + timezone.timedelta(days=30)

    tyres = Tyre.objects.filter(organization=org) if org else Tyre.objects.all()
    tyre_insps = TyreInspection.objects.filter(tyre__organization=org) if org else TyreInspection.objects.all()
    prs = PurchaseRequest.objects.filter(organization=org) if org else PurchaseRequest.objects.all()
    pos = PurchaseOrder.objects.filter(organization=org) if org else PurchaseOrder.objects.all()

    return render(request, "release3/dashboard.html", {
        "title": "Procurement & Tyres",
        "tyres": tyres.count(),
        "tyres_replace": tyre_insps.filter(condition="Replace").count(),
        "requests_pending": prs.filter(status__in=["Submitted", "Approved"]).count(),
        "orders_due": pos.filter(status__in=["Issued", "PartReceived"], expected_at__lte=soon).count(),
        "recent_requests": prs[:8],
        "recent_orders": pos[:8],
    })


CONFIG = {
    "tyres": (Tyre, TyreForm, "Tyres"),
    "fitments": (TyreFitment, TyreFitmentForm, "Tyre fitments"),
    "tyre-inspections": (TyreInspection, TyreInspectionForm, "Tyre inspections"),
    "vendors": (VendorProfile, VendorProfileForm, "Vendor profiles"),
    "purchase-requests": (PurchaseRequest, PurchaseRequestForm, "Purchase requests"),
    "purchase-orders": (PurchaseOrder, PurchaseOrderForm, "Purchase orders"),
    "goods-receipts": (GoodsReceipt, GoodsReceiptForm, "Goods receipts"),
    "reminder-rules": (ReminderRule, ReminderRuleForm, "Reminder rules"),
}


def _qs(model, org):
    names = {f.name for f in model._meta.fields}
    if org is None:
        return model.objects.all()
    if "organization" in names:
        return model.objects.filter(organization=org)
    if "tyre" in names:
        return model.objects.filter(tyre__organization=org)
    if "vendor" in names:
        return model.objects.filter(vendor__organization=org)
    return model.objects.none()


@login_required
def records(request, kind):
    if kind not in CONFIG:
        raise PermissionDenied
    model, form, title = CONFIG[kind]
    return render(request, "release3/list.html", {"title": title, "kind": kind, "rows": _qs(model, _org(request))[:250]})


@login_required
def record_edit(request, kind, pk=None):
    if kind not in CONFIG:
        raise PermissionDenied
    blocked = _require_single_org_write(request, kind)
    if blocked:
        return blocked
    if not _can(request, "edit" if pk else "create"):
        raise PermissionDenied
    model, form_class, title = CONFIG[kind]
    org = _org(request)
    obj = get_object_or_404(_qs(model, org), pk=pk) if pk else None
    form = form_class(request.POST or None, instance=obj)
    if form.is_valid():
        row = form.save(commit=False)
        if hasattr(row, "organization_id") and not row.organization_id:
            row.organization = org
        if isinstance(row, PurchaseRequest) and not row.requested_by_id:
            row.requested_by = request.user
        if isinstance(row, TyreInspection) and not row.inspected_by_id:
            row.inspected_by = request.user
        if isinstance(row, GoodsReceipt) and not row.received_by_id:
            row.received_by = request.user
        row.full_clean()
        row.save()
        messages.success(request, f"{title[:-1]} saved.")
        return redirect("release3_records", kind=kind)
    return render(request, "release3/form.html", {"title": f"{'Edit' if obj else 'New'} {title[:-1]}", "kind": kind, "form": form})


@login_required
def approve_request(request, pk):
    if request.method != "POST" or not _can(request, "approve"):
        raise PermissionDenied
    blocked = _require_single_org_write(request, "purchase-requests")
    if blocked:
        return blocked
    pr = get_object_or_404(PurchaseRequest, organization=_org(request), pk=pk)
    if pr.requested_by_id == request.user.id:
        raise PermissionDenied("Requester cannot approve their own request.")
    if pr.status != "Submitted":
        raise PermissionDenied("Only submitted requests can be approved.")
    pr.status = "Approved"
    pr.approved_by = request.user
    pr.full_clean()
    pr.save(update_fields=["status", "approved_by", "updated_at"])
    messages.success(request, f"{pr.request_no} approved.")
    return redirect("release3_records", kind="purchase-requests")
