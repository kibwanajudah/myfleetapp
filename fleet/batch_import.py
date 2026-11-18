import csv, io, re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.db import transaction
from django.utils import timezone
from .models import (
    Organization, Location, VehicleType, Vehicle, Driver,
    MeterReading, InventoryItem, FuelTransaction
)

IMPORTABLE_KINDS = {"vehicle", "driver", "fuel", "item"}

SAMPLE_HEADERS = {
    "vehicle": ["Registration number", "Asset description", "Asset type", "Site", "Odometer", "Status"],
    "driver": ["Name", "Driver ID", "Employee number", "Mobile number", "Site"],
    "item": ["item_code", "description", "unit_of_measure", "reorder_level", "standard_cost"],
    "fuel": ["external_ref", "registration_no", "transaction_at", "fuel_type", "litres", "unit_price"],
}

SAMPLE_ROWS = {
    "vehicle": [["UA 258CG", "Kayoola Diesel Coach", "Heavy Passenger Vehicle - Bus - Single Decker", "Kira Motors", "22177", "Available"]],
    "driver": [["Abas MANDU", "417", "12974742 - C,CE,D1,D", "+256775552661", "TILENGA Site Fleet_CFAO_TANGI"]],
    "item": [["FLT-OIL-01", "15W40 Engine Oil", "Litres", "50", "18000"]],
    "fuel": [["FUEL-001", "UA 258CG", "2026-11-17 08:30", "Diesel", "120.5", "5150"]],
}

SKIP_DRIVER_PREFIXES = (
    "automatically created driver", "emergency tag", "unknown",
    "unmatched extended driverid", "installer", "reserve "
)


def _get_val(row, *candidates):
    norm_map = {" ".join(k.split()).lower(): (v or "").strip() for k, v in row.items() if k}
    for c in candidates:
        if c.lower() in norm_map:
            return norm_map[c.lower()]
    return ""


def _parse_make_model(desc, reg_no):
    clean = desc.strip()
    if reg_no:
        reg_compact = reg_no.replace(" ", "")
        tokens = clean.split()
        if tokens and tokens[0].replace(" ", "").upper() == reg_compact.upper():
            clean = " ".join(tokens[1:]).strip()
        elif len(tokens) >= 2 and (tokens[0] + tokens[1]).upper() == reg_compact.upper():
            clean = " ".join(tokens[2:]).strip()
    parts = clean.split(None, 1)
    if len(parts) == 2:
        return parts[0][:80], parts[1][:80]
    if len(parts) == 1:
        return parts[0][:80], "Standard"
    return "Fleet", "Vehicle"


def _parse_permit(raw_emp, fallback_id):
    s = raw_emp.strip()
    if not s or "@" in s:
        return f"LIC-{fallback_id}", ""
    # Handle formats like "12974742 - C,CE,D1,D" or "14242319/C1,C,D1,D" or "C, CE, D1, D"
    m = re.match(r"^([A-Za-z0-9]{5,20})\s*[-/,\s]\s*(.+)$", s)
    if m:
        return m.group(1)[:60], m.group(2).strip()[:80]
    if re.match(r"^[A-Za-z0-9]{5,20}$", s):
        return s[:60], ""
    return f"LIC-{fallback_id}", s[:80]


@transaction.atomic
def process_csv_upload(kind, file_obj, user, org=None):
    if org is None:
        raise ValueError("Select an active organization before importing records.")

    raw = file_obj.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))
    count = 0

    if kind == "vehicle":
        default_loc, _ = Location.objects.get_or_create(organization=org, code="MAIN", defaults={"name": "Main Depot"})
        for row in reader:
            reg = " ".join(_get_val(row, "Registration number", "registration_no").split()).upper()
            desc = _get_val(row, "Asset description", "description")
            asset_type = _get_val(row, "Asset type", "vehicle_type")
            site = _get_val(row, "Site", "location")
            odo_raw = _get_val(row, "Odometer", "current_odometer_km")
            status_raw = _get_val(row, "Status", "status")

            if not reg:
                continue

            vtype = None
            if asset_type:
                vtype, _ = VehicleType.objects.get_or_create(name=asset_type[:80])

            loc = default_loc
            if site:
                loc, _ = Location.objects.get_or_create(
                    organization=org,
                    code=site[:30].upper(),
                    defaults={"name": site[:120]},
                )

            make, model_name = _parse_make_model(desc, reg)
            status = "Active" if status_raw.lower() in {"", "available", "active"} else (
                status_raw if status_raw in {"Active", "Unsafe", "Maintenance", "Disposed"} else "Active"
            )

            odo_val = None
            if odo_raw:
                try:
                    odo_val = Decimal(odo_raw.replace(",", ""))
                except InvalidOperation:
                    odo_val = None

            vehicle, _ = Vehicle.objects.update_or_create(
                organization=org,
                registration_no=reg,
                defaults={
                    "vehicle_type": vtype,
                    "location": loc,
                    "make": make,
                    "model": model_name,
                    "status": status,
                    **({"current_odometer_km": odo_val} if odo_val is not None else {}),
                },
            )
            if odo_val is not None:
                MeterReading.objects.create(
                    vehicle=vehicle, reading_type="Odometer", reading=odo_val,
                    source_type="CSVImport", is_confirmed=True
                )
            count += 1

    elif kind == "driver":
        default_expiry = timezone.localdate() + timezone.timedelta(days=365)
        for idx, row in enumerate(reader, start=2):
            name = " ".join(_get_val(row, "Name", "full_name").split())
            drv_id = _get_val(row, "Driver ID", "employee_no")
            emp_raw = _get_val(row, "Employee number", "licence_no")
            site = _get_val(row, "Site", "status")

            if not name or name.lower().startswith(SKIP_DRIVER_PREFIXES):
                continue

            emp_no = (drv_id or f"DRV-{idx}")[:40]
            lic_no, lic_classes = _parse_permit(emp_raw, f"{org.pk.hex[:6]}-{emp_no}")
            status = "Inactive" if "decommissioned" in site.lower() else "Active"

            # Ensure licence_no stays unique across DB
            existing_lic = Driver.objects.filter(licence_no=lic_no).exclude(organization=org, employee_no=emp_no).first()
            if existing_lic:
                lic_no = f"{lic_no}-{emp_no}"[:60]

            Driver.objects.update_or_create(
                organization=org,
                employee_no=emp_no,
                defaults={
                    "full_name": name[:150],
                    "status": status,
                    "licence_no": lic_no,
                    "licence_classes": lic_classes,
                    "licence_expiry": default_expiry,
                },
            )
            count += 1

    elif kind == "item":
        for row in reader:
            code = _get_val(row, "item_code").upper()
            desc = _get_val(row, "description")
            if not code or not desc:
                continue
            InventoryItem.objects.update_or_create(
                organization=org,
                item_code=code[:40],
                defaults={
                    "description": desc[:200],
                    "unit_of_measure": _get_val(row, "unit_of_measure") or "Unit",
                    "reorder_level": Decimal(_get_val(row, "reorder_level") or "0"),
                    "standard_cost": Decimal(_get_val(row, "standard_cost") or "0"),
                },
            )
            count += 1

    elif kind == "fuel":
        for row in reader:
            reg = " ".join(_get_val(row, "registration_no", "Registration number").split()).upper()
            vehicle = Vehicle.objects.filter(organization=org, registration_no=reg).first()
            if not vehicle:
                continue
            litres = Decimal(_get_val(row, "litres") or "0")
            unit_price = Decimal(_get_val(row, "unit_price") or "0")
            FuelTransaction.objects.create(
                organization=org,
                external_ref=_get_val(row, "external_ref") or f"CSV-{timezone.now().timestamp()}",
                vehicle=vehicle,
                transaction_at=timezone.now(),
                fuel_type=_get_val(row, "fuel_type") or "Diesel",
                litres=litres,
                unit_price=unit_price,
                total_cost=litres * unit_price,
                validation_status="Confirmed",
            )
            count += 1

    return count
