from django.contrib import admin
from .models import *
@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):list_display=("code","name","organization","location","active");list_filter=("organization","active")
@admin.register(ServiceBay)
class ServiceBayAdmin(admin.ModelAdmin):list_display=("code","workshop","bay_type","capacity_tonnes","active");list_filter=("bay_type","active","workshop__organization")
@admin.register(BayBooking)
class BayBookingAdmin(admin.ModelAdmin):list_display=("bay","work_order","technician","starts_at","ends_at","status");list_filter=("organization","status")
@admin.register(SupplierInvoice)
class SupplierInvoiceAdmin(admin.ModelAdmin):list_display=("invoice_no","vendor","purchase_order","invoice_date","due_date","total","status");list_filter=("organization","status")
for m in [TechnicianProfile,CostCentre,FleetBudget]:admin.site.register(m)

@admin.register(WorkOrderTechnicianAssignment)
class WorkOrderTechnicianAssignmentAdmin(admin.ModelAdmin):
    list_display=("work_order","technician","lead_mechanic","active","assigned_by","created_at")
    list_filter=("active","lead_mechanic","technician__organization")
    search_fields=("work_order__work_order_no","technician__employee_no","technician__user__username")
