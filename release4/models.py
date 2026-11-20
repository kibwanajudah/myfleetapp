import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum
from django.utils import timezone
from fleet.models import Organization, Location, WorkOrder, Department, Vendor
from release3.models import PurchaseOrder, GoodsReceipt

class TimeStamped(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: abstract=True

class Workshop(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="workshops")
    code=models.CharField(max_length=30)
    name=models.CharField(max_length=120)
    location=models.ForeignKey(Location,on_delete=models.PROTECT)
    active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","code"],name="r4_uq_workshop_org_code")]
        ordering=["code"]
    def __str__(self): return f"{self.code} - {self.name}"

class ServiceBay(TimeStamped):
    BAY_TYPES=[("General","General service"),("Heavy","Heavy repair"),("Inspection","Inspection"),("Tyre","Tyre bay"),("Wash","Wash bay")]
    workshop=models.ForeignKey(Workshop,on_delete=models.PROTECT,related_name="bays")
    code=models.CharField(max_length=30)
    bay_type=models.CharField(max_length=20,choices=BAY_TYPES,default="General")
    capacity_tonnes=models.DecimalField(max_digits=8,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)])
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["workshop","code"],name="r4_uq_bay_workshop_code")]
    def __str__(self): return f"{self.workshop.code}/{self.code}"

class TechnicianProfile(TimeStamped):
    SKILLS=[("General","General mechanic"),("Electrical","Auto electrical"),("Tyre","Tyre technician"),("Body","Body repair"),("Inspection","Inspector")]
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="technician_profile")
    employee_no=models.CharField(max_length=40)
    primary_skill=models.CharField(max_length=20,choices=SKILLS)
    hourly_rate=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","employee_no"],name="r4_uq_technician_org_employee")]
    def __str__(self): return f"{self.employee_no} - {self.user.get_full_name() or self.user.username}"

class BayBooking(TimeStamped):
    STATUS=[("Planned","Planned"),("Confirmed","Confirmed"),("InProgress","In progress"),("Completed","Completed"),("Cancelled","Cancelled")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    bay=models.ForeignKey(ServiceBay,on_delete=models.PROTECT,related_name="bookings")
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="bay_bookings")
    technician=models.ForeignKey(TechnicianProfile,on_delete=models.PROTECT,null=True,blank=True)
    starts_at=models.DateTimeField()
    ends_at=models.DateTimeField()
    status=models.CharField(max_length=20,choices=STATUS,default="Planned")
    notes=models.CharField(max_length=250,blank=True)
    class Meta: ordering=["-starts_at"]
    def clean(self):
        if self.ends_at <= self.starts_at: raise ValidationError("Booking end must be after start.")
        if self.bay.workshop.organization_id != self.organization_id or self.work_order.organization_id != self.organization_id: raise ValidationError("Booking, bay and work order must share one organization.")
        clash=BayBooking.objects.exclude(pk=self.pk).filter(bay=self.bay,status__in=["Planned","Confirmed","InProgress"],starts_at__lt=self.ends_at,ends_at__gt=self.starts_at)
        if clash.exists(): raise ValidationError("This service bay is already booked during the selected time.")
    def __str__(self): return f"{self.bay} - {self.work_order}"

class CostCentre(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="cost_centres")
    code=models.CharField(max_length=30)
    name=models.CharField(max_length=120)
    department=models.ForeignKey(Department,on_delete=models.PROTECT,null=True,blank=True)
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","code"],name="r4_uq_costcentre_org_code")]
    def __str__(self): return f"{self.code} - {self.name}"

class FleetBudget(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    cost_centre=models.ForeignKey(CostCentre,on_delete=models.PROTECT,related_name="budgets")
    fiscal_year=models.PositiveSmallIntegerField()
    category=models.CharField(max_length=30,choices=[("Maintenance","Maintenance"),("Fuel","Fuel"),("Tyres","Tyres"),("Procurement","Procurement"),("Compliance","Compliance")])
    amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["cost_centre","fiscal_year","category"],name="r4_uq_budget_period_category")]
    def __str__(self): return f"{self.cost_centre.code} {self.fiscal_year} {self.category}"

class SupplierInvoice(TimeStamped):
    STATUS=[("Draft","Draft"),("Matched","Matched"),("Exception","Exception"),("Approved","Approved"),("Paid","Paid")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="supplier_invoices")
    invoice_no=models.CharField(max_length=60)
    vendor=models.ForeignKey(Vendor,on_delete=models.PROTECT)
    purchase_order=models.ForeignKey(PurchaseOrder,on_delete=models.PROTECT,related_name="invoices")
    goods_receipt=models.ForeignKey(GoodsReceipt,on_delete=models.PROTECT,null=True,blank=True,related_name="invoices")
    invoice_date=models.DateField(default=timezone.localdate)
    due_date=models.DateField()
    currency=models.CharField(max_length=3,default="UGX")
    subtotal=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
    tax=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    status=models.CharField(max_length=20,choices=STATUS,default="Draft")
    approved_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True)
    cost_centre=models.ForeignKey(CostCentre,on_delete=models.PROTECT)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","vendor","invoice_no"],name="r4_uq_invoice_vendor_no")]
        ordering=["-invoice_date"]
    @property
    def total(self): return self.subtotal+self.tax
    def clean(self):
        if self.vendor.organization_id != self.organization_id or self.purchase_order.organization_id != self.organization_id: raise ValidationError("Invoice, vendor and purchase order must share one organization.")
        if self.goods_receipt_id and self.goods_receipt.purchase_order_id != self.purchase_order_id: raise ValidationError("Goods receipt must belong to the selected purchase order.")
        if self.approved_by_id and self.status not in {"Approved","Paid"}: raise ValidationError("Approver is only allowed for approved or paid invoices.")
    def __str__(self): return f"{self.invoice_no} - {self.vendor}"

class WorkOrderTechnicianAssignment(TimeStamped):
    """Tenant-safe many-to-many assignment of registered technicians to work orders."""
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="technician_assignments")
    technician=models.ForeignKey(TechnicianProfile,on_delete=models.PROTECT,related_name="work_order_assignments")
    assigned_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="mechanic_assignments_made",null=True,blank=True)
    lead_mechanic=models.BooleanField(default=False)
    active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["work_order","technician"],name="r4_uq_workorder_technician")]
        ordering=["-lead_mechanic","technician__employee_no"]
    def clean(self):
        if self.work_order.organization_id != self.technician.organization_id:
            raise ValidationError("Work order and technician must belong to the same organization.")
    def __str__(self):
        return f"{self.work_order} - {self.technician}"
