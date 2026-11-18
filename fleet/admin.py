from django.contrib import admin
from .models import (
    Organization, OrganizationMembership, Location, Department, VehicleType,
    Driver, Vehicle, Attachment, VehicleDocument, VehicleAssignment, MeterReading,
    InspectionTemplate, InspectionItem, Inspection, InspectionResult, Defect,
    MaintenancePlan, ServiceReminder, Vendor, WorkOrder, WorkOrderTask,
    WorkOrderLabour, WorkOrderCost, ApprovalRule, WorkOrderApproval, VehicleDowntime,
    FuelStation, FuelCard, FuelImportBatch, FuelTransaction, FuelException,
    InventoryItem, StockLocation, StockMovement, WorkOrderPart,
    Notification, AuditLog, BackupRun
)

admin.site.site_header = "ApexFleet"
admin.site.site_title = "ApexFleet System Admin"
admin.site.index_title = "Fleet Configuration & Master Data"
admin.site.enable_nav_sidebar = True


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "timezone", "created_at")
    search_fields = ("name", "timezone")



from django import forms as _admin_forms

MODULE_CHOICES = [
    ("vehicle", "Vehicles"),
    ("driver", "Drivers"),
    ("inspection", "Inspections (DVIR)"),
    ("defect", "Defects"),
    ("maintenance", "PM Plans"),
    ("workorder", "Work Orders"),
    ("customer", "Customers"),
    ("order", "Orders & Dispatch"),
    ("journey", "Journey Management"),
    ("fuel", "Fuel Logs"),
    ("item", "Parts Inventory"),
    ("movement", "Stock Ledger"),
    ("reports", "Analytics & Reports"),
]

class OrganizationMembershipAdminForm(_admin_forms.ModelForm):
    modules = _admin_forms.MultipleChoiceField(
        choices=MODULE_CHOICES,
        widget=_admin_forms.CheckboxSelectMultiple,
        required=False,
        label="Permitted Modules (leave all unchecked for Full Access)",
    )

    class Meta:
        model = OrganizationMembership
        fields = ["user", "organization", "role", "custom_role", "is_default", "modules"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            raw = (self.instance.allowed_modules or "").strip()
            if raw and raw != "all":
                self.fields["modules"].initial = [x.strip() for x in raw.split(",")]
            else:
                self.fields["modules"].initial = [k for k, _ in MODULE_CHOICES]

    def save(self, commit=True):
        inst = super().save(commit=False)
        selected = self.cleaned_data.get("modules") or []
        if not selected or len(selected) == len(MODULE_CHOICES):
            inst.allowed_modules = "all"
        else:
            inst.allowed_modules = ",".join(selected)
        if commit:
            inst.save()
        return inst

@admin.register(OrganizationMembership)
class OrganizationMembershipAdmin(admin.ModelAdmin):
    form = OrganizationMembershipAdminForm
    list_display = ("user", "organization", "role", "custom_role", "allowed_modules", "is_default")
    list_filter = ("organization", "role", "is_default")
    search_fields = ("user__username", "user__email", "organization__name")


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "organization", "created_at")
    list_filter = ("organization",)
    search_fields = ("code", "name", "organization__name")


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "created_at")
    list_filter = ("organization",)
    search_fields = ("name", "organization__name")


@admin.register(VehicleType)
class VehicleTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ("employee_no", "full_name", "organization", "licence_no", "licence_expiry", "status")
    list_filter = ("organization", "status")
    search_fields = ("employee_no", "full_name", "licence_no")


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("registration_no", "vin", "make", "model", "model_year", "organization", "location", "status", "current_odometer_km")
    list_filter = ("organization", "status", "vehicle_type", "location")
    search_fields = ("registration_no", "vin", "make", "model")


@admin.register(InspectionTemplate)
class InspectionTemplateAdmin(admin.ModelAdmin):
    list_display = ("name", "vehicle_type", "version", "is_published")
    list_filter = ("vehicle_type", "is_published")
    search_fields = ("name",)


@admin.register(InspectionItem)
class InspectionItemAdmin(admin.ModelAdmin):
    list_display = ("display_order", "label", "template", "severity_on_fail", "is_required")
    list_filter = ("template", "severity_on_fail", "is_required")
    search_fields = ("label", "template__name")


@admin.register(Inspection)
class InspectionAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "driver", "inspection_type", "status", "performed_at")
    list_filter = ("inspection_type", "status", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "driver__full_name", "driver__employee_no")


@admin.register(Defect)
class DefectAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "severity", "status", "description", "reported_at")
    list_filter = ("severity", "status", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "description")


@admin.register(MaintenancePlan)
class MaintenancePlanAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "name", "interval_days", "interval_km", "last_service_date", "last_service_km")
    list_filter = ("vehicle__organization",)
    search_fields = ("vehicle__registration_no", "name")


@admin.register(ServiceReminder)
class ServiceReminderAdmin(admin.ModelAdmin):
    list_display = ("maintenance_plan", "status", "due_date", "due_km", "generated_at")
    list_filter = ("status",)
    search_fields = ("maintenance_plan__vehicle__registration_no", "maintenance_plan__name")


@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "status")
    list_filter = ("organization", "status")
    search_fields = ("name",)


@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ("work_order_no", "vehicle", "organization", "origin_type", "status", "estimated_cost", "opened_at")
    list_filter = ("organization", "status", "origin_type")
    search_fields = ("work_order_no", "vehicle__registration_no", "description")


@admin.register(FuelStation)
class FuelStationAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "organization")
    list_filter = ("organization",)
    search_fields = ("name", "location")


@admin.register(FuelTransaction)
class FuelTransactionAdmin(admin.ModelAdmin):
    list_display = ("external_ref", "vehicle", "driver", "litres", "total_cost", "validation_status", "transaction_at")
    list_filter = ("organization", "validation_status", "fuel_type")
    search_fields = ("external_ref", "vehicle__registration_no", "driver__full_name")


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ("item_code", "description", "organization", "unit_of_measure", "reorder_level", "standard_cost")
    list_filter = ("organization",)
    search_fields = ("item_code", "description")


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("item", "stock_location", "movement_type", "quantity", "unit_cost", "occurred_at")
    list_filter = ("movement_type", "stock_location")
    search_fields = ("item__item_code", "item__description", "note")


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("occurred_at", "organization", "actor_user", "entity_type", "action")
    list_filter = ("organization", "entity_type", "action")
    search_fields = ("entity_type", "action", "actor_user__username")


# Register remaining supporting models cleanly
for m in [
    Attachment, VehicleDocument, VehicleAssignment, MeterReading,
    InspectionResult, WorkOrderTask, WorkOrderLabour, WorkOrderCost,
    ApprovalRule, WorkOrderApproval, VehicleDowntime, FuelCard,
    FuelImportBatch, FuelException, StockLocation, WorkOrderPart,
    Notification, BackupRun
]:
    if not admin.site.is_registered(m):
        admin.site.register(m)

from .models import JourneyPlan
@admin.register(JourneyPlan)
class JourneyPlanAdmin(admin.ModelAdmin):
    list_display = ("journey_no", "vehicle", "driver", "origin", "destination", "risk_level", "status", "planned_departure")
    list_filter = ("organization", "status", "risk_level")
    search_fields = ("journey_no", "vehicle__registration_no", "driver__full_name", "origin", "destination")

from .models import Customer, TransportOrder

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("customer_code", "name", "contact_person", "phone", "organization", "status")
    list_filter = ("organization", "status")
    search_fields = ("customer_code", "name", "contact_person", "phone", "tax_id")

@admin.register(TransportOrder)
class TransportOrderAdmin(admin.ModelAdmin):
    list_display = ("order_no", "customer", "service_type", "pickup_location", "dropoff_location", "vehicle", "driver", "quoted_amount", "status")
    list_filter = ("organization", "status", "service_type")
    search_fields = ("order_no", "customer__name", "reference_po", "pickup_location", "dropoff_location", "vehicle__registration_no")

from .models import NavigationItem

@admin.register(NavigationItem)
class NavigationItemAdmin(admin.ModelAdmin):
    list_display = ("label", "module_key", "group", "display_order", "is_active", "global_visibility")
    list_editable = ("group", "display_order", "is_active")
    list_filter = ("group", "is_active")
    search_fields = ("label", "module_key", "url_path")
    ordering = ("group", "display_order", "label")
    list_per_page = 100

    @admin.display(description="Scope", ordering="is_active")
    def global_visibility(self, obj):
        return "All users" if obj.is_active else "Hidden"

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


from .models import OrganizationRole

class OrganizationRoleAdminForm(_admin_forms.ModelForm):
    modules = _admin_forms.MultipleChoiceField(
        choices=MODULE_CHOICES,
        widget=_admin_forms.CheckboxSelectMultiple,
        required=False,
        label="Permitted Modules (leave all unchecked for Full Access)",
    )

    class Meta:
        model = OrganizationRole
        fields = ["organization", "name", "description", "modules", "can_create", "can_edit", "can_approve", "can_import_export"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            raw = (self.instance.allowed_modules or "").strip()
            if raw and raw != "all":
                self.fields["modules"].initial = [x.strip() for x in raw.split(",")]
            else:
                self.fields["modules"].initial = [k for k, _ in MODULE_CHOICES]

    def save(self, commit=True):
        inst = super().save(commit=False)
        selected = self.cleaned_data.get("modules") or []
        if not selected or len(selected) == len(MODULE_CHOICES):
            inst.allowed_modules = "all"
        else:
            inst.allowed_modules = ",".join(selected)
        if commit:
            inst.save()
        return inst

@admin.register(OrganizationRole)
class OrganizationRoleAdmin(admin.ModelAdmin):
    form = OrganizationRoleAdminForm
    list_display = ("name", "organization", "allowed_modules", "can_create", "can_edit", "can_approve", "can_import_export")
    list_filter = ("organization", "can_create", "can_edit", "can_approve", "can_import_export")
    search_fields = ("name", "description", "organization__name")


from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

User = get_user_model()

class OrganizationMembershipInline(admin.TabularInline):
    model = OrganizationMembership
    extra = 1
    fields = ("organization", "role", "custom_role", "allowed_modules", "is_default")

if admin.site.is_registered(User):
    admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    inlines = [OrganizationMembershipInline]

from .models import DriverCertificate
@admin.register(DriverCertificate)
class DriverCertificateAdmin(admin.ModelAdmin):
    list_display = ("driver", "certificate_type", "certificate_no", "issuing_authority", "expiry_date")
    list_filter = ("certificate_type", "driver__organization")
    search_fields = ("driver__full_name", "driver__employee_no", "certificate_no", "custom_title")

from .models import VehicleCertificate
@admin.register(VehicleCertificate)
class VehicleCertificateAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "certificate_type", "certificate_no", "issuing_authority", "expiry_date")
    list_filter = ("certificate_type", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "certificate_no", "custom_title")
