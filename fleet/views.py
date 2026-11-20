from .audit import record_audit, _serialize_instance, _to_uuid_or_namespace
import csv, io
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Sum, Q as _Q
from django.utils import timezone
from decimal import Decimal
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404,redirect,render
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from .forms import *
from .models import *

def _tenant_qs(model, tenant):
    field_names = {f.name for f in model._meta.fields}
    if "organization" in field_names:
        return model.objects.filter(organization=tenant)
    if "vehicle" in field_names:
        return model.objects.filter(vehicle__organization=tenant)
    if "item" in field_names:
        return model.objects.filter(item__organization=tenant)
    return model.objects.all()

CONFIG={
"vehicle":(Vehicle,VehicleForm,"Vehicles"),"driver":(Driver,DriverForm,"Drivers"),"workorder":(WorkOrder,WorkOrderForm,"Work orders"),
"inspection":(Inspection,InspectionForm,"Inspections"),"defect":(Defect,DefectForm,"Defects"),"maintenance":(MaintenancePlan,MaintenancePlanForm,"Maintenance plans"),
"fuel":(FuelTransaction,FuelTransactionForm,"Fuel transactions"),"item":(InventoryItem,InventoryItemForm,"Inventory items"),"movement":(StockMovement,StockMovementForm,"Stock movements"),"journey":(JourneyPlan,JourneyPlanForm,"Journey plans"),"customer":(Customer,CustomerForm,"Customers"),"order":(TransportOrder,TransportOrderForm,"Orders")}
@login_required
def dashboard(request):
    org = getattr(request, "org", None)
    today = timezone.localdate()
    soon = today + timezone.timedelta(days=30)

    v_qs = _scope_org(Vehicle.objects.all(), request)
    d_qs = _scope_org(Driver.objects.all(), request)
    wo_qs = _scope_org(WorkOrder.objects.all(), request)
    ord_qs = _scope_org(TransportOrder.objects.all(), request)
    def_qs = _scope_org(Defect.objects.all(), request)
    item_qs = _scope_org(InventoryItem.objects.all(), request)
    rem_qs = ServiceReminder.objects.filter(maintenance_plan__vehicle__organization=org) if org else ServiceReminder.objects.all()

    overdue_pm = rem_qs.filter(status="Overdue").count()
    duesoon_pm = rem_qs.filter(status="DueSoon").count()

    out_of_stock, low_stock_cnt, low_list = 0, 0, []
    for i in item_qs[:150]:
        bal = StockMovement.objects.filter(item=i).aggregate(v=Sum("quantity"))["v"] or 0
        if bal <= 0:
            out_of_stock += 1
            low_list.append((i, bal))
        elif bal <= i.reorder_level:
            low_stock_cnt += 1
            low_list.append((i, bal))

    expired_drv = d_qs.filter(licence_expiry__lt=today).count()
    expiring_drv = d_qs.filter(licence_expiry__gte=today, licence_expiry__lte=soon).count()

    # Actionable Maintenance & Defect Queue (like "Issue WO" rows)
    due_queue = []
    for r in rem_qs.filter(status__in=["Overdue", "DueSoon"]).select_related("maintenance_plan__vehicle")[:6]:
        veh = r.maintenance_plan.vehicle
        due_queue.append({
            "vehicle": veh,
            "reason": f"{r.status} ({r.maintenance_plan.name})",
            "is_urgent": r.status == "Overdue",
        })
    for df in def_qs.filter(status__in=["Open", "Planned"]).select_related("vehicle")[:6]:
        due_queue.append({
            "vehicle": df.vehicle,
            "reason": f"{df.severity} Defect ({df.description[:38]}...)" if len(df.description) > 38 else f"{df.severity} Defect ({df.description})",
            "is_urgent": df.severity in {"Critical", "Major"},
        })

    # Donut Chart Metrics
    wo_open = wo_qs.filter(status__in=["Draft", "Open"]).count()
    wo_prog = wo_qs.filter(status__in=["InProgress", "PendingApproval"]).count()
    wo_tot = wo_open + wo_prog
    wo_open_pct = int(round((wo_open / wo_tot) * 100)) if wo_tot else 50

    ord_conf = ord_qs.filter(status__in=["Draft", "Confirmed"]).count()
    ord_disp = ord_qs.filter(status="Dispatched").count()
    ord_tot = ord_conf + ord_disp
    ord_conf_pct = int(round((ord_conf / ord_tot) * 100)) if ord_tot else 50

    # 6-Month Fleet Spend Bar Chart (Fuel + Completed Maintenance)
    monthly_bars = []
    for m_offset in range(5, -1, -1):
        target = today.replace(day=1) - timezone.timedelta(days=m_offset * 28)
        yr, mo = target.year, target.month
        f_cost = FuelTransaction.objects.filter(
            **({"organization": org} if org else {}),
            transaction_at__year=yr, transaction_at__month=mo
        ).aggregate(v=Sum("total_cost"))["v"] or 0
        m_cost = WorkOrderCost.objects.filter(
            **({"work_order__organization": org} if org else {}),
            work_order__opened_at__year=yr, work_order__opened_at__month=mo
        ).aggregate(v=Sum("amount"))["v"] or 0
        total_m = float(f_cost) + float(m_cost)
        monthly_bars.append({"label": f"{mo:02d}/{str(yr)[2:]}", "amount": total_m})
    max_bar = max([b["amount"] for b in monthly_bars] + [1.0])
    for b in monthly_bars:
        b["height_pct"] = max(6, int(round((b["amount"] / max_bar) * 100))) if b["amount"] > 0 else 4

    return render(request, "fleet/dashboard.html", {
        "title": "Control Center",
        "vehicles": v_qs.count(),
        "unsafe": v_qs.filter(status="Unsafe").count(),
        "drivers": d_qs.filter(status="Active").count(),
        "overdue_pm": overdue_pm,
        "duesoon_pm": duesoon_pm,
        "due_total": overdue_pm + duesoon_pm,
        "out_of_stock": out_of_stock,
        "low_stock_cnt": low_stock_cnt,
        "inv_low_total": out_of_stock + low_stock_cnt,
        "expired_drv": expired_drv,
        "expiring_drv": expiring_drv,
        "drv_due_total": expired_drv + expiring_drv,
        "low_stock": low_list[:5],
        "due_queue": due_queue[:8],
        "wo_open": wo_open,
        "wo_prog": wo_prog,
        "wo_tot": wo_tot,
        "wo_open_pct": wo_open_pct,
        "ord_conf": ord_conf,
        "ord_disp": ord_disp,
        "ord_tot": ord_tot,
        "ord_conf_pct": ord_conf_pct,
        "monthly_bars": monthly_bars,
    })

def _require_active_org_for_write(request, kind=None):
    """Every mutation must resolve to exactly one tenant."""
    org = getattr(request, "org", None)
    if getattr(request, "is_all_orgs", False) or org is None:
        messages.error(request, "All Organizations is read-only. Select one organization before changing records.")
        return None, redirect("module_list", kind=kind) if kind in CONFIG else redirect("dashboard")
    return org, None


def _check_module_access(request, kind):
    if getattr(request.user, "is_superuser", False) or getattr(request.user, "is_staff", False):
        return
    allowed = getattr(request, "allowed_modules", set())
    if kind not in allowed:
        raise PermissionDenied("You do not have permission to access this module in the active organization.")

def _scope_org(qs, request):
    org = getattr(request, "org", None)
    if not org:
        return qs
    field_names = {f.name for f in qs.model._meta.fields}
    if "organization" in field_names:
        return qs.filter(organization=org)
    if "vehicle" in field_names:
        return qs.filter(vehicle__organization=org)
    if "driver" in field_names:
        return qs.filter(driver__organization=org)
    if "item" in field_names:
        return qs.filter(item__organization=org)
    return qs


@login_required
def live_search(request):
    """Tenant-scoped, permission-aware live search across visible fleet modules."""
    term = (request.GET.get("q") or "").strip()
    if len(term) < 2:
        return JsonResponse({"query": term, "results": [], "minimum": 2})

    allowed = set(getattr(request, "allowed_modules", []) or [])
    is_admin = request.user.is_superuser or request.user.is_staff
    results = []

    # Include matching module pages from NavigationItem so users can search pages by name
    for nav in NavigationItem.objects.filter(is_active=True, label__icontains=term).order_by("group", "display_order"):
        if is_admin or not nav.module_key or nav.module_key in allowed:
            results.append({
                "label": nav.label,
                "subtitle": f"Module Page • {nav.get_group_display()}",
                "url": nav.url_path,
            })

    for kind, (model, _form, title) in CONFIG.items():
        if not is_admin and kind not in allowed:
            continue

        query = _Q()
        searchable = False
        for field in model._meta.fields:
            if field.get_internal_type() in {"CharField", "TextField", "EmailField"}:
                query |= _Q(**{f"{field.name}__icontains": term})
                searchable = True
            elif field.name == "vehicle":
                query |= (
                    _Q(vehicle__registration_no__icontains=term)
                    | _Q(vehicle__make__icontains=term)
                    | _Q(vehicle__model__icontains=term)
                )
                searchable = True
            elif field.name == "driver":
                query |= (
                    _Q(driver__full_name__icontains=term)
                    | _Q(driver__employee_no__icontains=term)
                )
                searchable = True
            elif field.name == "item":
                query |= (
                    _Q(item__item_code__icontains=term)
                    | _Q(item__description__icontains=term)
                )
                searchable = True

        if not searchable:
            continue

        rows = _scope_org(model.objects.all(), request).filter(query).distinct()[:6]
        for row in rows:
            status = getattr(row, "status", "") or ""
            subtitle_parts = [title.rstrip("s")]
            if status:
                subtitle_parts.append(str(status))
            results.append({
                "kind": kind,
                "module": title,
                "label": str(row),
                "subtitle": " · ".join(subtitle_parts),
                "url": reverse("module_detail", kwargs={"kind": kind, "pk": row.pk}),
            })
            if len(results) >= 30:
                break
        if len(results) >= 30:
            break

    response = JsonResponse({"query": term, "results": results, "count": len(results)})
    response["Cache-Control"] = "no-store"
    return response

@login_required
def module_list(request, kind):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)

    q = (request.GET.get("q") or "").strip()
    status_val = (request.GET.get("status") or "").strip()
    sort_val = (request.GET.get("sort") or "-created_at").strip()

    if q:
        query = _Q()
        for f in model._meta.fields:
            if f.get_internal_type() in {"CharField", "TextField"}:
                query |= _Q(**{f"{f.name}__icontains": q})
            elif f.name == "vehicle":
                query |= _Q(vehicle__registration_no__icontains=q) | _Q(vehicle__make__icontains=q)
            elif f.name == "driver":
                query |= _Q(driver__full_name__icontains=q) | _Q(driver__employee_no__icontains=q)
            elif f.name == "item":
                query |= _Q(item__item_code__icontains=q) | _Q(item__description__icontains=q)
        qs = qs.filter(query)

    status_choices = []
    status_field = next((f for f in model._meta.fields if f.name == "status"), None)
    if status_field and getattr(status_field, "choices", None):
        status_choices = list(status_field.choices)
        if status_val:
            qs = qs.filter(status=status_val)

    allowed_sorts = {"-created_at", "created_at", "-updated_at", "updated_at"}
    if sort_val not in allowed_sorts:
        sort_val = "-created_at"
    qs = qs.order_by(sort_val)

    # Build the list display from every concrete model field. This keeps the
    # retrieval page aligned with the actual record schema instead of showing
    # only Record, Status, Created and Updated.
    # Exclude framework-managed metadata from the operational list page.
    # Primary keys remain available internally for links, selection and actions.
    system_field_names = {"id", "created_at", "updated_at", "created_by", "updated_by"}
    display_fields = [
        field for field in model._meta.concrete_fields
        if not field.primary_key and field.name not in system_field_names
    ]
    display_rows = []
    for obj in qs[:500]:
        cells = []
        for field in display_fields:
            display = getattr(obj, f"get_{field.name}_display", None)
            value = display() if callable(display) else getattr(obj, field.name)
            if value in (None, ""):
                value = "—"
            cells.append({"name": field.name, "value": value})
        display_rows.append({"object": obj, "cells": cells})

    return render(request, "fleet/module_list.html", {
        "title": title,
        "rows": display_rows,
        "display_fields": display_fields,
        "kind": kind,
        "q": q,
        "status_val": status_val,
        "status_choices": status_choices,
        "sort_val": sort_val,
        "total_count": qs.count(),
    })

@login_required
@require_http_methods(["GET", "POST"])
def edit(request, kind, pk=None):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    model, form_cls, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk) if pk else None
    perms = getattr(request, "perms", {})
    is_admin = request.user.is_superuser or request.user.is_staff
    if obj and not (is_admin or perms.get("can_edit")):
        raise PermissionDenied("Your role does not allow editing records.")
    if not obj and not (is_admin or perms.get("can_create")):
        raise PermissionDenied("Your role does not allow creating records.")
    if obj and hasattr(obj, "editable") and not obj.editable:
        raise PermissionDenied("This record is locked in its current status and cannot be edited.")
    if isinstance(obj, WorkOrder) and not obj.editable:
        raise PermissionDenied("Completed or closed work orders cannot be edited.")

    if kind == "workorder":
        form = form_cls(request.POST or None, request.FILES or None, instance=obj, organization=org)
    else:
        form = form_cls(request.POST or None, request.FILES or None, instance=obj, organization=org) if kind == "workorder" else form_cls(request.POST or None, request.FILES or None, instance=obj)

    # Hide organization field from user — system assigns request.org automatically
    if "organization" in form.fields:
        del form.fields["organization"]

    # Also scope foreign-key dropdowns on the form to the active organization
    if org:
        for fname, field in form.fields.items():
            if hasattr(field, "queryset") and field.queryset is not None:
                rel_fields = {f.name for f in field.queryset.model._meta.fields}
                if "organization" in rel_fields:
                    field.queryset = field.queryset.filter(organization=org)
                elif "vehicle" in rel_fields:
                    field.queryset = field.queryset.filter(vehicle__organization=org)
                elif "location" in rel_fields:
                    field.queryset = field.queryset.filter(location__organization=org)

    if request.method == "POST" and form.is_valid():
        row = form.save(commit=False)
        if hasattr(row, "organization_id"):
            row.organization = org
        if isinstance(row, WorkOrder) and not row.requested_by_id:
            row.requested_by = request.user
        try:
            row.full_clean()
            row.save()
            if isinstance(row, WorkOrder):
                from release4.models import WorkOrderTechnicianAssignment
                selected = list(form.cleaned_data.get("assigned_mechanics") or [])
                selected_ids = {t.pk for t in selected}
                WorkOrderTechnicianAssignment.objects.filter(work_order=row).exclude(technician_id__in=selected_ids).update(active=False)
                for index, technician in enumerate(selected):
                    assignment, _ = WorkOrderTechnicianAssignment.objects.get_or_create(
                        work_order=row, technician=technician,
                        defaults={"assigned_by": request.user, "lead_mechanic": index == 0, "active": True},
                    )
                    assignment.assigned_by = request.user
                    assignment.lead_mechanic = index == 0
                    assignment.active = True
                    assignment.full_clean()
                    assignment.save()
        except (ValidationError, ValueError) as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, f"{title[:-1]} saved.")
            if kind == "vehicle" and not obj:
                messages.info(request, "Now upload the vehicle's Insurance, Roadworthiness, and Inspection certificates.")
                return redirect("vehicle_certificates", pk=row.pk)
            if kind == "driver" and not obj:
                messages.info(request, "Now upload the driver's Driving Licence, Defensive Driving, and Medical certificates.")
                return redirect("driver_certificates", pk=row.pk)
            return redirect("module_list", kind=kind)

    return render(request, "fleet/form.html", {
        "form": form,
        "title": f"{'Edit' if obj else 'New'} {title[:-1]}",
    })

from .report_engine import REPORT_TYPES, build_custom_report, get_allowed_report_categories

@login_required
def reports(request):
    _check_module_access(request, "reports")
    org = getattr(request, "org", None)

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "save_preset" and org:
            title = (request.POST.get("preset_title") or "").strip()
            if title:
                SavedReport.objects.create(
                    organization=org,
                    created_by=request.user,
                    title=title[:120],
                    report_type=request.POST.get("type", "vehicles"),
                    status_filter=(request.POST.get("status") or "").strip(),
                    date_from=request.POST.get("date_from") or None,
                    date_to=request.POST.get("date_to") or None,
                )
                messages.success(request, f"Saved custom report '{title}'.")
        elif action == "delete_preset" and org:
            SavedReport.objects.filter(organization=org, pk=request.POST.get("preset_id")).delete()
            messages.success(request, "Removed saved report preset.")
        return redirect(request.get_full_path())

    report_categories, allowed_report_types, user_role_label = get_allowed_report_categories(request)
    allowed_keys = {key for key, _label in allowed_report_types}
    rtype = (request.GET.get("type") or "vehicles").strip()
    if rtype not in allowed_keys:
        rtype = next(iter(allowed_keys), "vehicles")
    status_filter = (request.GET.get("status") or "").strip()
    date_from = (request.GET.get("date_from") or "").strip() or None
    date_to = (request.GET.get("date_to") or "").strip() or None

    report_data = build_custom_report(org, rtype, status_filter, date_from, date_to)

    if request.GET.get("format") == "csv":
        if not (request.user.is_superuser or request.user.is_staff or getattr(request, "perms", {}).get("can_import_export")):
            raise PermissionDenied("Your role does not allow exporting reports to CSV.")
        resp = HttpResponse(content_type="text/csv")
        resp["Content-Disposition"] = f'attachment; filename="apexfleet_{rtype}_report.csv"'
        w = csv.writer(resp)
        w.writerow(report_data["headers"])
        for r in report_data["rows"]:
            w.writerow(r)
        return resp

    saved_presets = SavedReport.objects.filter(organization=org) if org else SavedReport.objects.none()
    return render(request, "fleet/reports.html", {
        "title": "Custom Reports & Analytics",
        "report_types": allowed_report_types,
        "report_categories": report_categories,
        "user_role_label": user_role_label,
        "status_filter": status_filter,
        "date_from": date_from or "",
        "date_to": date_to or "",
        "saved_presets": saved_presets,
        **report_data,
    })

@login_required
def export_csv(request, kind):
    if kind not in CONFIG: raise PermissionDenied
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_import_export")):
        raise PermissionDenied("Your role does not allow CSV exports.")
    model, _, _ = CONFIG[kind]
    fields = [f.name for f in model._meta.fields if f.name not in {"created_at", "updated_at"}]
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{kind}.csv"'
    writer = csv.writer(response); writer.writerow(fields)
    for obj in _scope_org(model.objects.all(), request): writer.writerow([getattr(obj, f) for f in fields])
    return response

import csv as _csv
from django.http import HttpResponse, JsonResponse as _HttpResponse
from django.contrib import messages as _messages
from django.shortcuts import render as _render, redirect as _redirect
from .batch_import import IMPORTABLE_KINDS, SAMPLE_HEADERS, SAMPLE_ROWS, process_csv_upload

@login_required
def batch_sample_csv(request, kind):
    if kind == "inspection":
        resp = _HttpResponse(content_type="text/csv")
        resp["Content-Disposition"] = 'attachment; filename="inspection_sample.csv"'
        writer = _csv.writer(resp)
        writer.writerow(["Drivers' Name", "Registration Number", "Current Odometer Reading(KM)", "General Comment"])
        return resp
    if kind not in IMPORTABLE_KINDS:
        return _redirect("module_list", kind=kind)
    resp = _HttpResponse(content_type="text/csv")
    resp["Content-Disposition"] = f'attachment; filename="{kind}_sample.csv"'
    writer = _csv.writer(resp)
    writer.writerow(SAMPLE_HEADERS[kind])
    for r in SAMPLE_ROWS[kind]:
        writer.writerow(r)
    return resp

@login_required
@require_http_methods(["GET", "POST"])
def batch_upload(request, kind):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_import_export")):
        raise PermissionDenied("Your role does not allow CSV imports.")
    if kind == "inspection":
        error = None
        if request.method == "POST":
            f = request.FILES.get("csv_file")
            try:
                cnt = import_inspection_csv(f, org)
                _messages.success(request, f"Imported {cnt} inspection(s) and auto-logged defects.")
                return _redirect("module_list", kind="inspection")
            except Exception as exc:
                error = str(exc)
        return _render(request, "fleet/batch_upload.html", {"kind": "inspection", "title": "Inspections (DVIR)", "headers": ["Drivers' Name", "Registration Number", "Current Odometer Reading(KM)", "...14 checklist columns..."], "error": error})
    if kind not in IMPORTABLE_KINDS:
        return _redirect("module_list", kind=kind)
    error = None
    if request.method == "POST":
        f = request.FILES.get("csv_file")
        if not f:
            error = "Please choose a CSV file."
        else:
            try:
                count = process_csv_upload(kind, f, request.user, org)
                _messages.success(request, f"Successfully imported {count} {kind} record(s).")
                return _redirect("module_list", kind=kind)
            except Exception as exc:
                error = str(exc)
    return _render(request, "fleet/batch_upload.html", {
        "kind": kind,
        "title": kind.capitalize(),
        "headers": SAMPLE_HEADERS[kind],
        "error": error,
    })


from django.db import transaction as _tx
from .inspection_import import import_inspection_csv

@login_required
@_tx.atomic
def inspection_create(request):
    org, blocked = _require_active_org_for_write(request, "inspection")
    if blocked:
        return blocked
    _check_module_access(request, "inspection")
    selected_type = (request.POST.get("inspection_type") or request.GET.get("type") or "PreTrip").strip()
    if selected_type not in {"PreTrip", "PreMobilisation", "Technical"}:
        selected_type = "PreTrip"

    tpl = InspectionTemplate.objects.filter(inspection_type=selected_type, is_published=True).order_by("-version").first()
    if not tpl:
        vt, _ = VehicleType.objects.get_or_create(name="Light Vehicle")
        names = {"PreTrip": "Pre-Trip Checklist", "PreMobilisation": "Pre-Mobilisation Checklist", "Technical": "Technical Checklist"}
        tpl = InspectionTemplate.objects.create(inspection_type=selected_type, vehicle_type=vt, name=names[selected_type], version=1, is_published=True)

    items = list(tpl.items.all())

    if request.method == "POST":
        vehicle = get_object_or_404(_scope_org(Vehicle.objects.all(), request), pk=request.POST.get("vehicle"))
        driver = get_object_or_404(_scope_org(Driver.objects.all(), request), pk=request.POST.get("driver"))
        odo_raw = (request.POST.get("odometer_km") or "").strip()

        extra_labels = request.POST.getlist("custom_label[]")
        extra_sevs = request.POST.getlist("custom_severity[]")
        extra_res = request.POST.getlist("custom_result[]")
        extra_cmts = request.POST.getlist("custom_comment[]")

        custom_entries = []
        next_order = max([i.display_order for i in items], default=0) + 1
        for i, raw_lbl in enumerate(extra_labels):
            lbl = (raw_lbl or "").strip()
            if not lbl:
                continue
            sev = extra_sevs[i] if i < len(extra_sevs) and extra_sevs[i] in {"Minor", "Major", "Critical"} else "Major"
            res = extra_res[i] if i < len(extra_res) and extra_res[i] in {"Pass", "Fail", "NA"} else "Pass"
            cmt = (extra_cmts[i] if i < len(extra_cmts) else "").strip()
            if res == "Fail" and not cmt:
                messages.error(request, f"Comment required for failed custom item: {lbl}")
                return render(request, "fleet/inspection_form.html", {
                    "title": "New Vehicle Inspection", "template": tpl, "items": items, "selected_type": selected_type,
                    "vehicles": _scope_org(Vehicle.objects.all(), request), "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
                })
            ni = InspectionItem.objects.create(template=tpl, label=lbl[:200], severity_on_fail=sev, is_required=False, display_order=next_order)
            next_order += 1
            custom_entries.append((ni, res, cmt))

        for item in items:
            if request.POST.get(f"res_{item.pk}") == "Fail" and not (request.POST.get(f"cmt_{item.pk}") or "").strip():
                messages.error(request, f"Comment required for failed item #{item.display_order}: {item.label}")
                return render(request, "fleet/inspection_form.html", {
                    "title": "New Vehicle Inspection", "template": tpl, "items": items, "selected_type": selected_type,
                    "vehicles": _scope_org(Vehicle.objects.all(), request), "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
                })

        meter = None
        if odo_raw:
            odo_val = Decimal(odo_raw)
            meter = MeterReading.objects.create(vehicle=vehicle, reading_type="Odometer", reading=odo_val, source_type="Inspection", is_confirmed=True)
            if not vehicle.current_odometer_km or odo_val > vehicle.current_odometer_km:
                vehicle.current_odometer_km = odo_val
                vehicle.save(update_fields=["current_odometer_km", "updated_at"])

        insp = Inspection.objects.create(vehicle=vehicle, template=tpl, driver=driver, inspection_type=selected_type, status="Submitted", meter_reading=meter)
        defects_logged = 0
        for item, res, cmt in [(it, request.POST.get(f"res_{it.pk}", "Pass"), (request.POST.get(f"cmt_{it.pk}") or "").strip()) for it in items] + custom_entries:
            ir = InspectionResult.objects.create(inspection=insp, item=item, result=res, comment=cmt)
            if res == "Fail":
                Defect.objects.create(vehicle=vehicle, inspection_result=ir, severity=item.severity_on_fail, description=f"[{item.label}] {cmt}")
                defects_logged += 1

        record_audit(request, insp, "CREATE", {}, {"inspection_type": selected_type, "vehicle": str(vehicle), "defects": defects_logged})
        messages.success(request, f"{tpl.get_inspection_type_display()} saved for {vehicle}. {defects_logged} defect(s) auto-logged.")
        return redirect("module_list", kind="inspection")

    return render(request, "fleet/inspection_form.html", {
        "title": "New Vehicle Inspection",
        "template": tpl,
        "items": items,
        "selected_type": selected_type,
        "vehicles": _scope_org(Vehicle.objects.all(), request),
        "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
    })

@login_required
def journey_edit(request, pk=None):
    org, blocked = _require_active_org_for_write(request, "journey")
    if blocked:
        return blocked
    _check_module_access(request, "journey")
    qs = _scope_org(JourneyPlan.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk) if pk else None

    q_defs = [
        ("q_rested_fit", "Have you had at least 7 hours of rest in the last 24 hours and feel fit to drive?"),
        ("q_no_alcohol_meds", "Are you completely free from alcohol, drugs, or drowsy medication?"),
        ("q_permit_valid", "Are you carrying a valid driving permit for this vehicle class?"),
        ("q_pretrip_done", "Have you completed a pre-trip vehicle inspection with zero critical defects?"),
        ("q_seatbelts_cargo", "Are all seatbelts functional and is cargo/luggage properly secured?"),
        ("q_route_weather_briefed", "Have you been briefed on route blackspots, speed limits, and weather conditions?"),
        ("q_ivms_comms_working", "Are IVMS tracking, panic button, and communication devices active and charged?"),
        ("q_no_unauthorized_passengers", "Do you commit to zero unauthorized passengers and zero mobile phone use while driving?"),
    ]

    if request.method == "POST":
        vehicle = get_object_or_404(_scope_org(Vehicle.objects.all(), request), pk=request.POST.get("vehicle"))
        driver = get_object_or_404(_scope_org(Driver.objects.all(), request), pk=request.POST.get("driver"))
        if not obj:
            obj = JourneyPlan(organization=org)

        obj.vehicle = vehicle
        obj.driver = driver
        obj.origin = (request.POST.get("origin") or "").strip()
        obj.destination = (request.POST.get("destination") or "").strip()
        obj.waypoints = (request.POST.get("waypoints") or "").strip()
        obj.purpose = (request.POST.get("purpose") or "").strip()
        obj.planned_departure = request.POST.get("planned_departure")
        obj.estimated_arrival = request.POST.get("estimated_arrival")
        obj.passenger_count = int(request.POST.get("passenger_count") or 0)
        obj.risk_level = request.POST.get("risk_level", "Low")
        obj.status = request.POST.get("status", "Submitted")
        obj.driver_declaration_notes = (request.POST.get("driver_declaration_notes") or "").strip()

        all_passed = True
        for field_name, _ in q_defs:
            val = request.POST.get(field_name) == "yes"
            setattr(obj, field_name, val)
            if not val:
                all_passed = False

        if not all_passed:
            obj.risk_level = "High"
            if obj.status in {"Approved", "InTransit"}:
                obj.status = "Rejected"
            messages.warning(request, "One or more road safety checks failed — journey placed on Safety Hold (High Risk).")
        else:
            if obj.status == "Approved" and not obj.approved_by_id:
                obj.approved_by = request.user
            messages.success(request, f"Journey Plan saved ({obj.safety_score}/8 road safety checks passed).")

        obj.save()
        record_audit(request, obj, "UPDATE" if pk else "CREATE", {}, {"journey_no": obj.journey_no, "status": obj.status})
        return redirect("module_list", kind="journey")

    safety_questions = [(fname, label, getattr(obj, fname) if obj else True) for fname, label in q_defs]
    return render(request, "fleet/journey_form.html", {
        "title": f"Edit Journey {obj.journey_no}" if obj else "New Journey Management Plan",
        "obj": obj,
        "vehicles": _scope_org(Vehicle.objects.all(), request),
        "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
        "safety_questions": safety_questions,
    })

from django.db.models import ProtectedError as _ProtectedError
from .status_flow import log_status_change, get_progress_context

@login_required
def module_detail(request, kind, pk):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk)

    # Display every stored field so retrieving a record never hides data entered
    # by the user. System identifiers and timestamps are included for auditability.
    fields = []
    for f in model._meta.concrete_fields:
        label = str(f.verbose_name).replace("_", " ").title()
        disp_fn = getattr(obj, f"get_{f.name}_display", None)
        val = disp_fn() if callable(disp_fn) else getattr(obj, f.name)
        if isinstance(val, Decimal):
            val = f"{val:,.1f}"
        elif val in (None, ""):
            val = "—"
        fields.append((label, val))
    if kind == "workorder":
        mechanics = obj.technician_assignments.filter(active=True).select_related("technician__user")
        fields.append(("Assigned Mechanics", ", ".join(str(a.technician) for a in mechanics) or "—"))

    inspection_results = obj.results.select_related("item").order_by("item__display_order") if kind == "inspection" else None
    safety_checks = None
    if kind == "journey":
        safety_checks = [
            ("Had at least 7 hours of rest in the last 24h and fit to drive?", obj.q_rested_fit),
            ("Free from alcohol, drugs, or drowsy medication?", obj.q_no_alcohol_meds),
            ("Carrying valid driving permit for this vehicle class?", obj.q_permit_valid),
            ("Completed pre-trip inspection with zero critical defects?", obj.q_pretrip_done),
            ("All seatbelts functional and cargo properly secured?", obj.q_seatbelts_cargo),
            ("Briefed on route blackspots, speed limits, and weather?", obj.q_route_weather_briefed),
            ("IVMS tracking, panic button, and comms active and charged?", obj.q_ivms_comms_working),
            ("Committed to zero unauthorized passengers and zero phone use?", obj.q_no_unauthorized_passengers),
        ]

    return render(request, "fleet/detail.html", {
        "title": f"{title[:-1]} Details",
        "kind": kind,
        "obj": obj,
        "is_editable": getattr(obj, "editable", True),
        "fields": fields,
        "inspection_results": inspection_results,
        "safety_checks": safety_checks,
        "driver_certs": obj.certificates.all() if kind == "driver" else None,
        "vehicle_certs": obj.certificates.all() if kind == "vehicle" else None,
        "audit_logs": AuditLog.objects.filter(entity_type=model.__name__, entity_id=_to_uuid_or_namespace(obj.pk)).select_related("actor_user").order_by("-occurred_at")[:25],
        **get_progress_context(kind, obj),
    })


@login_required
@require_http_methods(["POST"])
def advance_status(request, kind, pk):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    if kind not in {"workorder", "order"}:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    obj = get_object_or_404(_scope_org(model.objects.all(), request), pk=pk)
    new_st = (request.POST.get("to_status") or "").strip()
    note = (request.POST.get("status_note") or "").strip()

    if new_st == "Draft" and obj.status != "Draft":
        messages.error(request, "Submitted records cannot be reverted back to Draft status.")
        return redirect("module_detail", kind=kind, pk=pk)

    transitions = {
        "workorder": {"Draft":{"Open","Cancelled"},"Open":{"InProgress","Cancelled"},"InProgress":{"PendingApproval","Cancelled"},"PendingApproval":{"Completed","InProgress","Cancelled"},"Completed":{"Verified"},"Verified":set(),"Cancelled":set()},
        "order": {"Draft":{"Confirmed","Cancelled"},"Confirmed":{"Dispatched","Cancelled"},"Dispatched":{"Delivered","Cancelled"},"Delivered":{"Invoiced"},"Invoiced":set(),"Cancelled":set()},
    }
    valid_statuses = {value for value, _label in model.STATUS}
    if new_st not in valid_statuses or new_st not in transitions[kind].get(obj.status, set()):
        messages.error(request, f"Transition from {obj.status} to {new_st or 'blank'} is not allowed.")
        return redirect("module_detail", kind=kind, pk=pk)
    approval_targets = {"workorder":{"Completed","Verified"},"order":{"Delivered","Invoiced"}}
    perms = getattr(request, "perms", {})
    if new_st in approval_targets[kind] and not (request.user.is_superuser or request.user.is_staff or perms.get("can_approve")):
        raise PermissionDenied("Your role does not allow approving this transition.")
    if new_st in valid_statuses:
        old_st = obj.status
        obj.status = new_st
        if kind == "workorder" and new_st == "Completed" and not obj.completed_at:
            obj.completed_at = timezone.now()
        elif kind == "workorder" and new_st == "Verified" and not obj.verified_at:
            obj.verified_at = timezone.now()
        obj.save()
        log_status_change(getattr(request, "org", None), kind, obj, old_st, new_st, request.user, note)
        record_audit(request, obj, "STATUS_CHANGE", {"status": old_st}, {"status": new_st, "note": note})
        messages.success(request, f"{title[:-1]} status updated: {old_st} → {new_st}")
    return redirect("module_detail", kind=kind, pk=pk)



@login_required
@require_http_methods(["POST"])
def module_bulk_delete(request, kind):
    """Delete an explicitly selected set without cascades or cross-tenant access."""
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_approve")):
        raise PermissionDenied("Only administrators or authorized approvers can delete records.")

    selected = list(dict.fromkeys(request.POST.getlist("selected_records")))
    if not selected:
        messages.warning(request, "Select at least one record.")
        return redirect("module_list", kind=kind)
    if len(selected) > 500:
        messages.error(request, "A maximum of 500 records can be deleted in one action.")
        return redirect("module_list", kind=kind)

    model, _, title = CONFIG[kind]
    objects = list(_scope_org(model.objects.all(), request).filter(pk__in=selected))
    if len(objects) != len(selected):
        raise PermissionDenied("One or more selected records are unavailable in the active organization.")
    locked = [str(obj) for obj in objects if hasattr(obj, "editable") and not obj.editable]
    if locked:
        messages.error(request, "Bulk deletion stopped. Locked records: " + ", ".join(locked[:10]))
        return redirect("module_list", kind=kind)

    try:
        with _tx.atomic():
            labels = []
            for obj in objects:
                labels.append(str(obj))
                record_audit(request, obj, "DELETE", _serialize_instance(obj), {})
                # Individual delete calls deliberately trigger PROTECT checks.
                obj.delete()
    except _ProtectedError as exc:
        protected = ", ".join(str(item) for item in list(exc.protected_objects)[:10])
        messages.error(
            request,
            "No records were deleted. Cascading deletion is disabled and linked "
            f"records exist: {protected or 'protected dependencies'}."
        )
        return redirect("module_list", kind=kind)

    messages.success(request, f"Deleted {len(objects)} {title.lower()} record(s).")
    return redirect("module_list", kind=kind)

@login_required
@require_http_methods(["GET", "POST"])
def module_delete(request, kind, pk):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_approve")):
        raise PermissionDenied("Only administrators or authorized approvers can delete records.")

    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk)

    if hasattr(obj, "editable") and not obj.editable:
        messages.error(request, "Finalized records are locked and cannot be deleted.")
        return redirect("module_detail", kind=kind, pk=pk)

    if request.method == "POST":
        label = str(obj)
        try:
            snap = _serialize_instance(obj)
            record_audit(request, obj, "DELETE", snap, {})
            obj.delete()
            messages.success(request, f"Deleted {title[:-1]}: {label}")
            return redirect("module_list", kind=kind)
        except _ProtectedError:
            messages.error(request, f"Cannot delete '{label}' because linked operational records exist. Cascading deletion is disabled; remove or reassign each dependency explicitly.")
            return redirect("module_detail", kind=kind, pk=pk)

    return render(request, "fleet/confirm_delete.html", {
        "title": f"Delete {title[:-1]}",
        "singular_title": title[:-1],
        "kind": kind,
        "obj": obj,
    })
