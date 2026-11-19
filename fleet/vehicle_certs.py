from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Vehicle, VehicleCertificate
from .audit import record_audit


@login_required
def vehicle_certificates(request, pk):
    if not (request.user.is_superuser or request.user.is_staff or "vehicle" in getattr(request, "allowed_modules", set())):
        raise PermissionDenied("You do not have permission to manage vehicle certificates.")

    org = getattr(request, "org", None)
    qs = Vehicle.objects.filter(organization=org) if org else Vehicle.objects.all()
    vehicle = get_object_or_404(qs, pk=pk)

    if request.method == "POST":
        if getattr(request, "is_all_orgs", False) or org is None:
            messages.error(request, "All Organizations is read-only. Select one organization first.")
            return redirect("module_detail", kind="vehicle", pk=vehicle.pk)
        perms = getattr(request, "perms", {})
        if not (request.user.is_superuser or request.user.is_staff or perms.get("can_create") or perms.get("can_edit")):
            raise PermissionDenied("Your role does not allow adding vehicle certificates.")

        cert_type = (request.POST.get("certificate_type") or "InsuranceComprehensive").strip()
        custom_title = (request.POST.get("custom_title") or "").strip()
        cert_no = (request.POST.get("certificate_no") or "").strip()
        issuer = (request.POST.get("issuing_authority") or "").strip()
        issued_raw = (request.POST.get("issued_date") or "").strip()
        expiry_raw = (request.POST.get("expiry_date") or "").strip()
        try:
            issued_date = date.fromisoformat(issued_raw) if issued_raw else None
            expiry_date = date.fromisoformat(expiry_raw) if expiry_raw else None
        except ValueError:
            issued_date = None
            expiry_date = None
        notes = (request.POST.get("notes") or "").strip()
        doc_file = request.FILES.get("document_file")

        if not cert_no or not expiry_date:
            messages.error(request, "Certificate / Policy Number and Expiry Date are required.")
        else:
            cert = VehicleCertificate.objects.create(
                vehicle=vehicle,
                certificate_type=cert_type,
                custom_title=custom_title[:120],
                certificate_no=cert_no[:80],
                issuing_authority=issuer[:120],
                issued_date=issued_date,
                expiry_date=expiry_date,
                document_file=doc_file,
                notes=notes[:250],
            )
            record_audit(request, cert, "CREATE", {}, {"vehicle": str(vehicle), "certificate": str(cert)})
            messages.success(request, f"Added {cert.get_certificate_type_display()} for {vehicle.registration_no}.")
            return redirect("vehicle_certificates", pk=vehicle.pk)

    today = timezone.localdate()
    soon_cutoff = today + timezone.timedelta(days=30)
    certs = list(vehicle.certificates.all())

    return render(request, "fleet/vehicle_certificates.html", {
        "title": f"Vehicle Certificates — {vehicle.registration_no}",
        "vehicle": vehicle,
        "certs": certs,
        "cert_types": VehicleCertificate.CERT_TYPES,
        "today": today,
        "soon_cutoff": soon_cutoff,
    })
