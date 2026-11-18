from django.contrib import admin
from .models import *

@admin.register(Tyre)
class TyreAdmin(admin.ModelAdmin):
    list_display=("serial_no","manufacturer","size","organization","status","current_tread_mm","retread_count")
    list_filter=("organization","status","manufacturer")
    search_fields=("serial_no","manufacturer","pattern","size")
@admin.register(TyreFitment)
class TyreFitmentAdmin(admin.ModelAdmin):
    list_display=("tyre","vehicle","position","fitted_at","removed_at")
    list_filter=("position","vehicle__organization")
@admin.register(TyreInspection)
class TyreInspectionAdmin(admin.ModelAdmin):
    list_display=("tyre","inspected_at","tread_depth_mm","condition","inspected_by")
    list_filter=("condition","tyre__organization")
@admin.register(PurchaseRequest)
class PurchaseRequestAdmin(admin.ModelAdmin):
    list_display=("request_no","organization","requested_by","required_by","status","approved_by")
    list_filter=("organization","status")
    search_fields=("request_no","justification")
@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display=("po_no","organization","vendor","status","ordered_at","expected_at")
    list_filter=("organization","status")
for m in [VendorProfile,PurchaseRequestLine,GoodsReceipt,ReminderRule]:
    admin.site.register(m)
