from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Driver, DriverCertificate
from .audit import record_audit


@login_required
def driver_certificates(request, pk):
    if not (request.user.is_superuser or request.user.is_staff or "driver" in getattr(request, "allowed_modules", set())):
        raise PermissionDenied("You do not have permission to manage driver certificates.")

    org = getattr(request, "org", None)
    qs = Driver.objects.filter(organization=org) if org else Driver.objects.all()
    driver = get_object_or_404(qs, pk=pk)

    if request.method == "POST":
        if getattr(request, "is_all_orgs", False) or org is None:
            messages.error(request, "All Organizations is read-only. Select one organization first.")
            return redirect("module_detail", kind="driver", pk=driver.pk)
        perms = getattr(request, "perms", {})
        if not (request.user.is_superuser or request.user.is_staff or perms.get("can_create") or perms.get("can_edit")):
            raise PermissionDenied("Your role does not allow adding driver certificates.")

        cert_type = (request.POST.get("certificate_type") or "DrivingLicence").strip()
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
            messages.error(request, "Certificate Number and Expiry Date are required.")
        else:
            cert = DriverCertificate.objects.create(
                driver=driver,
                certificate_type=cert_type,
                custom_title=custom_title[:120],
                certificate_no=cert_no[:80],
                issuing_authority=issuer[:120],
                issued_date=issued_date,
                expiry_date=expiry_date,
                document_file=doc_file,
                notes=notes[:250],
            )
            record_audit(request, cert, "CREATE", {}, {"driver": str(driver), "certificate": str(cert)})
            messages.success(request, f"Added {cert.get_certificate_type_display()} for {driver.full_name}.")
            return redirect("driver_certificates", pk=driver.pk)

    today = timezone.localdate()
    soon_cutoff = today + timezone.timedelta(days=30)
    certs = list(driver.certificates.all())

    return render(request, "fleet/driver_certificates.html", {
        "title": f"Driver Certificates — {driver.full_name}",
        "driver": driver,
        "certs": certs,
        "cert_types": DriverCertificate.CERT_TYPES,
        "today": today,
        "soon_cutoff": soon_cutoff,
    })
