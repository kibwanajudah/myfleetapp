from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Vehicle, VehicleCertificate
from .audit import record_audit


def _can_manage(request):
    perms = getattr(request, "perms", {})
    return request.user.is_superuser or request.user.is_staff or perms.get("can_create") or perms.get("can_edit")


def _snapshot(cert):
    return {
        "certificate_type": cert.certificate_type,
        "custom_title": cert.custom_title,
        "certificate_no": cert.certificate_no,
        "issuing_authority": cert.issuing_authority,
        "issued_date": cert.issued_date.isoformat() if cert.issued_date else None,
        "expiry_date": cert.expiry_date.isoformat() if cert.expiry_date else None,
        "document_file": cert.document_file.name if cert.document_file else None,
        "notes": cert.notes,
    }


@login_required
def vehicle_certificates(request, pk):
    if not (request.user.is_superuser or request.user.is_staff or "vehicle" in getattr(request, "allowed_modules", set())):
        raise PermissionDenied("You do not have permission to manage vehicle certificates.")

    org = getattr(request, "org", None)
    vehicle_qs = Vehicle.objects.filter(organization=org) if org else Vehicle.objects.all()
    vehicle = get_object_or_404(vehicle_qs, pk=pk)
    certificate_qs = VehicleCertificate.objects.filter(vehicle=vehicle)
    editing = None

    edit_id = (request.GET.get("edit") or request.POST.get("certificate_id") or "").strip()
    if edit_id:
        editing = get_object_or_404(certificate_qs, pk=edit_id)

    if request.method == "POST":
        if getattr(request, "is_all_orgs", False) or org is None:
            messages.error(request, "All Organizations is read-only. Select one organization first.")
            return redirect("module_detail", kind="vehicle", pk=vehicle.pk)
        if not _can_manage(request):
            raise PermissionDenied("Your role does not allow adding or editing vehicle certificates.")

        cert_type = (request.POST.get("certificate_type") or "InsuranceComprehensive").strip()
        valid_types = {value for value, _ in VehicleCertificate.CERT_TYPES}
        if cert_type not in valid_types:
            cert_type = "Other"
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
        document_file = request.FILES.get("document_file")

        if not cert_no or not expiry_date:
            messages.error(request, "Certificate / Policy Number and a valid Expiry Date are required.")
        elif issued_date and expiry_date < issued_date:
            messages.error(request, "Expiry Date cannot be earlier than Issue Date.")
        else:
            cert = editing or VehicleCertificate(vehicle=vehicle)
            old_values = _snapshot(cert) if editing else {}
            cert.certificate_type = cert_type
            cert.custom_title = custom_title[:120]
            cert.certificate_no = cert_no[:80]
            cert.issuing_authority = issuer[:120]
            cert.issued_date = issued_date
            cert.expiry_date = expiry_date
            cert.notes = notes[:250]
            if document_file:
                cert.document_file = document_file
            cert.full_clean()
            cert.save()
            record_audit(request, cert, "UPDATE" if editing else "CREATE", old_values, _snapshot(cert))
            action = "Updated" if editing else "Added"
            messages.success(request, f"{action} {cert.get_certificate_type_display()} for {vehicle.registration_no}.")
            return redirect("vehicle_certificates", pk=vehicle.pk)

    today = timezone.localdate()
    soon_cutoff = today + timezone.timedelta(days=30)
    return render(request, "fleet/vehicle_certificates.html", {
        "title": f"Vehicle Certificates — {vehicle.registration_no}",
        "vehicle": vehicle,
        "certs": list(certificate_qs.order_by("expiry_date")),
        "cert_types": VehicleCertificate.CERT_TYPES,
        "today": today,
        "soon_cutoff": soon_cutoff,
        "editing": editing,
        "can_manage_certificates": (not getattr(request, "is_all_orgs", False)) and _can_manage(request),
    })
