from django.shortcuts import redirect
from .models import Organization, UserProfile

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = None
        if request.user.is_authenticated:
            # Allow superusers to switch active tenant from the top bar
            switch_id = request.GET.get("switch_org")
            if switch_id and request.user.is_superuser:
                org = Organization.objects.filter(pk=switch_id).first()
                if org:
                    request.session["active_org_id"] = str(org.pk)
                    return redirect(request.path)

            active_id = request.session.get("active_org_id")
            if active_id and request.user.is_superuser:
                request.tenant = Organization.objects.filter(pk=active_id).first()

            if not request.tenant:
                profile = getattr(request.user, "profile", None)
                if not profile:
                    default_org, _ = Organization.objects.get_or_create(name="ApexFleet")
                    profile = UserProfile.objects.create(user=request.user, organization=default_org)
                request.tenant = profile.organization

        return self.get_response(request)
