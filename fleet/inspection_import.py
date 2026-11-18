import csv, io
from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.db import transaction
from django.utils import timezone
from .models import (
    Organization, Location, VehicleType, Vehicle, Driver,
    MeterReading, InspectionTemplate, Inspection, InspectionResult, Defect
)

COLUMN_TO_ORDER = [
    ("Is your driving permit still Valid?", 1),
    ("Vehicle has ABS", 2),
    ("Vehicle has Airbags for driver and front passenger", 3),
    ("Vehicle has 3-point seat belt for all passengers and driver", 4),
    ("Vehicle has Head Rests", 5),
    ("Vehicle has IVMS", 6),
    ("two warning triangles", 7),
    ("self-start", 8),
    ("beyond the 4 year validity period", 9),
    ("missing wheel nuts and caps", 10),
    ("body appearance", 11),
    ("interior still in good condition", 12),
    ("hazard lights, head lights", 13),
    ("jump cables, shackles", 14),
]

def _find_col(row, snippet):
    for k, v in row.items():
        if k and snippet.lower() in " ".join(k.split()).lower():
            return (v or "").strip()
    return ""

@transaction.atomic
def import_inspection_csv(file_obj, org):
    raw = file_obj.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))

    if not org:
        raise ValueError("No active organization selected.")
    vtype, _ = VehicleType.objects.get_or_create(name="Light Vehicle / Pickup")
    tpl = InspectionTemplate.objects.filter(is_published=True).order_by("-version").first()
    if not tpl:
        raise ValueError("No published InspectionTemplate found. Seed the checklist first.")

    items_by_order = {i.display_order: i for i in tpl.items.all()}
    imported = 0

    for idx, row in enumerate(reader, start=2):
        reg_no = _find_col(row, "Registration Number").upper()
        driver_name = _find_col(row, "Drivers' Name") or _find_col(row, "Driver")
        site_name = _find_col(row, "Operational site") or "Main Depot"
        odo_raw = _find_col(row, "Current Odometer")
        general_comment = _find_col(row, "General Comment")

        if not reg_no or not driver_name:
            continue

        loc, _ = Location.objects.get_or_create(
            organization=org,
            code=site_name[:30].upper(),
            defaults={"name": site_name},
        )
        vehicle, _ = Vehicle.objects.get_or_create(
            organization=org,
            registration_no=reg_no,
            defaults={"vehicle_type": vtype, "location": loc, "make": "Fleet", "model": "Asset"},
        )

        emp_code = f"DRV-{abs(hash(driver_name.lower())) % 100000:05d}"
        driver, _ = Driver.objects.get_or_create(
            organization=org,
            full_name=driver_name,
            defaults={
                "employee_no": emp_code,
                "licence_no": f"LIC-{emp_code}",
                "licence_expiry": timezone.localdate() + timezone.timedelta(days=365),
            },
        )

        meter = None
        if odo_raw:
            try:
                odo_val = Decimal(odo_raw.replace(",", ""))
                meter = MeterReading.objects.create(
                    vehicle=vehicle, reading_type="Odometer", reading=odo_val,
                    source_type="Inspection", is_confirmed=True
                )
                if not vehicle.current_odometer_km or odo_val > vehicle.current_odometer_km:
                    vehicle.current_odometer_km = odo_val
                    vehicle.save(update_fields=["current_odometer_km", "updated_at"])
            except InvalidOperation:
                pass

        insp = Inspection.objects.create(
            vehicle=vehicle,
            template=tpl,
            driver=driver,
            inspection_type="PreTrip",
            status="Submitted",
            meter_reading=meter,
        )

        for snippet, order in COLUMN_TO_ORDER:
            item = items_by_order.get(order)
            if not item:
                continue
            val = _find_col(row, snippet)
            norm = val.lower()
            if norm in {"yes", "y", "ok", "pass", "true", "1"}:
                res, comment = "Pass", ""
            elif norm in {"na", "n/a", ""}:
                res, comment = "NA", ""
            else:
                res = "Fail"
                comment = f"{val}" + (f" ({general_comment})" if general_comment else "")

            ir = InspectionResult.objects.create(
                inspection=insp, item=item, result=res, comment=comment
            )
            if res == "Fail":
                Defect.objects.create(
                    vehicle=vehicle,
                    inspection_result=ir,
                    severity=item.severity_on_fail,
                    description=f"[{item.label}] {comment}",
                )

        imported += 1
    return imported
