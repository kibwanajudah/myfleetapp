from decimal import Decimal
from django.db.models import Sum
from .models import (
    Vehicle, Driver, Inspection, Defect, WorkOrder,
    TransportOrder, JourneyPlan, FuelTransaction, InventoryItem, StockMovement
)

REPORT_TYPES = [
    ("vehicles", "Fleet Asset & Odometer Register"),
    ("vehicle_certs", "Vehicle Insurance & Compliance Certificates"),
    ("driver_certs", "Driver Compliance & Safety Certificates"),
    ("drivers", "Driver Compliance & Permit Expiry"),
    ("inspections", "DVIR Vehicle Safety Inspections"),
    ("defects", "Vehicle Defects & Safety Holds"),
    ("workorders", "Maintenance & Work Order Costs"),
    ("orders", "Customer Orders & Dispatch Revenue"),
    ("journeys", "Journey Management & Road Safety"),
    ("fuel", "Fuel Consumption & Spend Ledger"),
    ("inventory", "Spare Parts Stock & Valuation"),
]

def _fmt(val):
    if val is None or val == "":
        return "0.0"
    try:
        return f"{Decimal(str(val)):,.1f}"
    except Exception:
        return str(val)

def build_custom_report(org, rtype, status_filter="", date_from=None, date_to=None):
    headers, rows, summary = [], [], []

    if rtype == "drivers":
        qs = Driver.objects.filter(organization=org) if org else Driver.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(licence_expiry__gte=date_from)
        if date_to: qs = qs.filter(licence_expiry__lte=date_to)
        headers = ["Employee No", "Full Name", "Licence No", "Classes", "Expiry Date", "Status"]
        for d in qs.order_by("full_name"):
            rows.append([d.employee_no, d.full_name, d.licence_no, d.licence_classes or "—", str(d.licence_expiry), d.status])
        summary = [("Total Drivers", str(len(rows))), ("Active Drivers", str(qs.filter(status="Active").count()))]

    elif rtype == "inspections":
        qs = Inspection.objects.filter(vehicle__organization=org) if org else Inspection.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(performed_at__date__gte=date_from)
        if date_to: qs = qs.filter(performed_at__date__lte=date_to)
        headers = ["Date", "Vehicle", "Driver", "Type", "Status"]
        for i in qs.select_related("vehicle", "driver").order_by("-performed_at"):
            rows.append([i.performed_at.strftime("%Y-%m-%d %H:%M"), str(i.vehicle), str(i.driver), i.get_inspection_type_display(), i.status])
        summary = [("Total Inspections", str(len(rows)))]

    elif rtype == "defects":
        qs = Defect.objects.filter(vehicle__organization=org) if org else Defect.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(reported_at__date__gte=date_from)
        if date_to: qs = qs.filter(reported_at__date__lte=date_to)
        headers = ["Reported Date", "Vehicle", "Severity", "Status", "Description"]
        for d in qs.select_related("vehicle").order_by("-reported_at"):
            rows.append([d.reported_at.strftime("%Y-%m-%d"), str(d.vehicle), d.severity, d.status, d.description[:90]])
        summary = [("Total Defects", str(len(rows))), ("Critical Defects", str(qs.filter(severity="Critical").count()))]

    elif rtype == "workorders":
        qs = WorkOrder.objects.filter(organization=org) if org else WorkOrder.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(opened_at__date__gte=date_from)
        if date_to: qs = qs.filter(opened_at__date__lte=date_to)
        headers = ["WO No", "Vehicle", "Origin", "Status", "Est. Cost", "Actual Cost"]
        tot_est, tot_act = Decimal(0), Decimal(0)
        for w in qs.select_related("vehicle").order_by("-opened_at"):
            act = Decimal(w.actual_cost)
            tot_est += w.estimated_cost
            tot_act += act
            rows.append([w.work_order_no, str(w.vehicle), w.origin_type, w.status, _fmt(w.estimated_cost), _fmt(act)])
        summary = [("Work Orders", str(len(rows))), ("Total Estimated", _fmt(tot_est)), ("Total Actual Cost", _fmt(tot_act))]

    elif rtype == "orders":
        qs = TransportOrder.objects.filter(organization=org) if org else TransportOrder.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(scheduled_pickup__date__gte=date_from)
        if date_to: qs = qs.filter(scheduled_pickup__date__lte=date_to)
        headers = ["Order No", "Customer", "Route", "Pickup Date", "Vehicle", "Status", "Quoted Amount"]
        tot_rev = Decimal(0)
        for o in qs.select_related("customer", "vehicle").order_by("-scheduled_pickup"):
            tot_rev += o.quoted_amount
            rows.append([o.order_no, o.customer.name, f"{o.pickup_location} → {o.dropoff_location}", o.scheduled_pickup.strftime("%Y-%m-%d"), str(o.vehicle or "Unassigned"), o.status, _fmt(o.quoted_amount)])
        summary = [("Total Orders", str(len(rows))), ("Total Quoted Revenue", _fmt(tot_rev))]

    elif rtype == "journeys":
        qs = JourneyPlan.objects.filter(organization=org) if org else JourneyPlan.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(planned_departure__date__gte=date_from)
        if date_to: qs = qs.filter(planned_departure__date__lte=date_to)
        headers = ["Journey No", "Vehicle", "Driver", "Route", "Departure", "Risk", "Safety Score", "Status"]
        for j in qs.select_related("vehicle", "driver").order_by("-planned_departure"):
            rows.append([j.journey_no, str(j.vehicle), str(j.driver), f"{j.origin} → {j.destination}", j.planned_departure.strftime("%Y-%m-%d %H:%M"), j.risk_level, f"{j.safety_score}/8", j.status])
        summary = [("Total Journeys", str(len(rows))), ("High Risk / Holds", str(qs.filter(risk_level="High").count()))]

    elif rtype == "fuel":
        qs = FuelTransaction.objects.filter(organization=org) if org else FuelTransaction.objects.all()
        if status_filter: qs = qs.filter(validation_status=status_filter)
        if date_from: qs = qs.filter(transaction_at__date__gte=date_from)
        if date_to: qs = qs.filter(transaction_at__date__lte=date_to)
        headers = ["Ref", "Date", "Vehicle", "Fuel Type", "Litres", "Unit Price", "Total Cost", "Status"]
        tot_l, tot_c = Decimal(0), Decimal(0)
        for f in qs.select_related("vehicle").order_by("-transaction_at"):
            tot_l += f.litres
            tot_c += f.total_cost
            rows.append([f.external_ref, f.transaction_at.strftime("%Y-%m-%d"), str(f.vehicle), f.fuel_type, _fmt(f.litres), _fmt(f.unit_price), _fmt(f.total_cost), f.validation_status])
        summary = [("Transactions", str(len(rows))), ("Total Litres", _fmt(tot_l)), ("Total Fuel Spend", _fmt(tot_c))]

    elif rtype == "inventory":
        qs = InventoryItem.objects.filter(organization=org) if org else InventoryItem.objects.all()
        headers = ["Item Code", "Description", "UoM", "Stock Balance", "Reorder Level", "Unit Cost", "Stock Value"]
        tot_val = Decimal(0)
        for it in qs.order_by("item_code"):
            bal = Decimal(StockMovement.objects.filter(item=it).aggregate(v=Sum("quantity"))["v"] or 0)
            val = bal * it.standard_cost
            tot_val += val
            rows.append([it.item_code, it.description, it.unit_of_measure, _fmt(bal), _fmt(it.reorder_level), _fmt(it.standard_cost), _fmt(val)])
        summary = [("SKU Count", str(len(rows))), ("Total Inventory Value", _fmt(tot_val))]

    else:  # default: vehicles
        rtype = "vehicles"
        qs = Vehicle.objects.filter(organization=org) if org else Vehicle.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(created_at__date__gte=date_from)
        if date_to: qs = qs.filter(created_at__date__lte=date_to)
        headers = ["Registration / VIN", "Make & Model", "Type", "Site", "Odometer (KM)", "Status"]
        for v in qs.select_related("vehicle_type", "location").order_by("registration_no"):
            rows.append([str(v), f"{v.make} {v.model}", str(v.vehicle_type or "—"), str(v.location), _fmt(v.current_odometer_km), v.status])
        summary = [("Total Vehicles", str(len(rows))), ("Active", str(qs.filter(status="Active").count())), ("Unsafe / Maint.", str(qs.exclude(status="Active").count()))]

    label = dict(REPORT_TYPES).get(rtype, "Custom Fleet Report")
    return {"report_type": rtype, "report_label": label, "headers": headers, "rows": rows, "summary": summary}
REPORT_TO_MODULE = {
    "vehicles": "vehicle",
    "vehicle_certs": "vehicle",
    "driver_certs": "driver",
    "drivers": "driver",
    "inspections": "inspection",
    "defects": "defect",
    "workorders": "workorder",
    "orders": "order",
    "journeys": "journey",
    "fuel": "fuel",
    "inventory": "item",
}

REPORT_CATEGORIES = [
    ("Fleet Assets", [
        ("vehicles", "Fleet Asset & Odometer Register"),
    ("vehicle_certs", "Vehicle Insurance & Compliance Certificates"),
    ("driver_certs", "Driver Compliance & Safety Certificates"),
        ("drivers", "Driver Compliance & Permit Expiry"),
    ]),
    ("Safety & Maintenance", [
        ("inspections", "DVIR Vehicle Safety Inspections"),
        ("defects", "Vehicle Defects & Safety Holds"),
        ("workorders", "Maintenance & Work Order Costs"),
    ]),
    ("Operations & Dispatch", [
        ("journeys", "Journey Management & Road Safety"),
        ("orders", "Customer Orders & Dispatch Revenue"),
    ]),
    ("Cost & Inventory (Management)", [
        ("fuel", "Fuel Consumption & Spend Ledger"),
        ("inventory", "Spare Parts Stock & Valuation"),
    ]),
]

# Financial/cost/revenue reports require Manager/Admin role or can_approve permission
FINANCIAL_REPORTS = {"workorders", "orders", "fuel", "inventory"}

def _user_role_context(request):
    user = getattr(request, "user", None)
    if getattr(user, "is_superuser", False) or getattr(user, "is_staff", False):
        return set(REPORT_TO_MODULE.values()), True, "System Administrator"

    allowed_mods = getattr(request, "allowed_modules", set())
    perms = getattr(request, "perms", {})
    org = getattr(request, "org", None)
    is_privileged = bool(perms.get("can_approve"))
    role_label = "Operator"

    if org and user and user.is_authenticated:
        from .models import OrganizationMembership
        mem = OrganizationMembership.objects.filter(user=user, organization=org).select_related("custom_role").first()
        if mem:
            if mem.custom_role:
                role_label = f"{mem.custom_role.name} ({mem.role})"
            else:
                role_label = mem.role
            if mem.role in {"Admin", "Manager"}:
                is_privileged = True

    return allowed_mods, is_privileged, role_label

def get_allowed_report_categories(request):
    allowed_mods, is_privileged, role_label = _user_role_context(request)
    categories = []
    flat = []
    for cat_name, items in REPORT_CATEGORIES:
        permitted_items = []
        for rkey, rlabel in items:
            if REPORT_TO_MODULE.get(rkey) not in allowed_mods:
                continue
            if rkey in FINANCIAL_REPORTS and not is_privileged:
                continue
            permitted_items.append((rkey, rlabel))
            flat.append((rkey, rlabel))
        if permitted_items:
            categories.append((cat_name, permitted_items))
    return categories, flat, role_label

def get_allowed_report_types(request):
    _, flat, _ = get_allowed_report_categories(request)
    return flat
