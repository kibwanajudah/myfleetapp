import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from fleet.models import Organization, Vehicle, InventoryItem, Vendor, WorkOrder

class TimeStamped(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: abstract = True

class Tyre(TimeStamped):
    STATUS = [("InStock","In stock"),("Fitted","Fitted"),("Repair","Under repair"),("Retread","Retread"),("Disposed","Disposed")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="tyres")
    serial_no = models.CharField(max_length=80)
    manufacturer = models.CharField(max_length=80)
    pattern = models.CharField(max_length=80, blank=True)
    size = models.CharField(max_length=40)
    purchase_date = models.DateField(null=True, blank=True)
    purchase_cost = models.DecimalField(max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=STATUS, default="InStock")
    current_tread_mm = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    retread_count = models.PositiveSmallIntegerField(default=0)
    notes = models.CharField(max_length=250, blank=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization","serial_no"], name="r3_uq_tyre_org_serial")]
        ordering = ["serial_no"]
    def __str__(self): return f"{self.serial_no} - {self.manufacturer} {self.size}"

class TyreFitment(TimeStamped):
    POSITIONS = [("FL","Front left"),("FR","Front right"),("RL1","Rear left 1"),("RL2","Rear left 2"),("RR1","Rear right 1"),("RR2","Rear right 2"),("SP","Spare")]
    tyre = models.ForeignKey(Tyre, on_delete=models.PROTECT, related_name="fitments")
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="tyre_fitments")
    position = models.CharField(max_length=10, choices=POSITIONS)
    fitted_at = models.DateField(default=timezone.localdate)
    fitted_odometer_km = models.DecimalField(max_digits=12, decimal_places=1, validators=[MinValueValidator(0)])
    removed_at = models.DateField(null=True, blank=True)
    removed_odometer_km = models.DecimalField(max_digits=12, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    removal_reason = models.CharField(max_length=150, blank=True)
    class Meta: ordering = ["-fitted_at"]
    def clean(self):
        if self.tyre.organization_id != self.vehicle.organization_id: raise ValidationError("Tyre and vehicle must belong to the same organization.")
        if self.removed_at and self.removed_at < self.fitted_at: raise ValidationError("Removal date cannot precede fitment date.")
        if self.removed_odometer_km is not None and self.removed_odometer_km < self.fitted_odometer_km: raise ValidationError("Removal odometer cannot be lower than fitment odometer.")
    def __str__(self): return f"{self.tyre.serial_no} on {self.vehicle} ({self.position})"

class TyreInspection(TimeStamped):
    tyre = models.ForeignKey(Tyre, on_delete=models.PROTECT, related_name="inspections")
    inspected_at = models.DateField(default=timezone.localdate)
    tread_depth_mm = models.DecimalField(max_digits=5, decimal_places=1, validators=[MinValueValidator(0)])
    pressure_kpa = models.DecimalField(max_digits=7, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    condition = models.CharField(max_length=30, choices=[("Good","Good"),("Monitor","Monitor"),("Repair","Repair"),("Replace","Replace")])
    notes = models.CharField(max_length=250, blank=True)
    inspected_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    class Meta: ordering = ["-inspected_at"]

class VendorProfile(TimeStamped):
    vendor = models.OneToOneField(Vendor, on_delete=models.PROTECT, related_name="release3_profile")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    tax_id = models.CharField(max_length=60, blank=True)
    payment_terms_days = models.PositiveSmallIntegerField(default=30)
    approved = models.BooleanField(default=False)
    rating = models.PositiveSmallIntegerField(default=3)
    def clean(self):
        if not 1 <= self.rating <= 5: raise ValidationError("Vendor rating must be from 1 to 5.")

class PurchaseRequest(TimeStamped):
    STATUS = [("Draft","Draft"),("Submitted","Submitted"),("Approved","Approved"),("Rejected","Rejected"),("Ordered","Ordered"),("Closed","Closed")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="purchase_requests")
    request_no = models.CharField(max_length=40)
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="release3_purchase_requests")
    required_by = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS, default="Draft")
    justification = models.TextField()
    work_order = models.ForeignKey(WorkOrder, on_delete=models.PROTECT, null=True, blank=True)
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True, related_name="release3_approved_requests")
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","request_no"], name="r3_uq_pr_org_no")]
        ordering=["-created_at"]
    def clean(self):
        if self.approved_by_id and self.approved_by_id == self.requested_by_id: raise ValidationError("Requester cannot approve their own purchase request.")
    def __str__(self): return self.request_no

class PurchaseRequestLine(TimeStamped):
    request = models.ForeignKey(PurchaseRequest, on_delete=models.PROTECT, related_name="lines")
    item = models.ForeignKey(InventoryItem, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    estimated_unit_cost = models.DecimalField(max_digits=18, decimal_places=2, validators=[MinValueValidator(0)])
    notes = models.CharField(max_length=200, blank=True)

class PurchaseOrder(TimeStamped):
    STATUS=[("Draft","Draft"),("Issued","Issued"),("PartReceived","Partially received"),("Received","Received"),("Cancelled","Cancelled")]
    id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="purchase_orders")
    po_no=models.CharField(max_length=40)
    request=models.ForeignKey(PurchaseRequest, on_delete=models.PROTECT, related_name="orders")
    vendor=models.ForeignKey(Vendor, on_delete=models.PROTECT, related_name="purchase_orders")
    status=models.CharField(max_length=20, choices=STATUS, default="Draft")
    ordered_at=models.DateField(default=timezone.localdate)
    expected_at=models.DateField(null=True, blank=True)
    currency=models.CharField(max_length=3, default="UGX")
    terms=models.CharField(max_length=250, blank=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","po_no"], name="r3_uq_po_org_no")]
        ordering=["-ordered_at"]
    def clean(self):
        if self.request.organization_id != self.organization_id or self.vendor.organization_id != self.organization_id: raise ValidationError("Purchase order, request and vendor must share one organization.")
    def __str__(self): return self.po_no

class GoodsReceipt(TimeStamped):
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT)
    receipt_no=models.CharField(max_length=40)
    purchase_order=models.ForeignKey(PurchaseOrder, on_delete=models.PROTECT, related_name="receipts")
    received_at=models.DateField(default=timezone.localdate)
    received_by=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    delivery_note=models.CharField(max_length=80, blank=True)
    notes=models.CharField(max_length=250, blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","receipt_no"], name="r3_uq_grn_org_no")]

class ReminderRule(TimeStamped):
    CATEGORY=[("VehicleCertificate","Vehicle certificate"),("DriverCertificate","Driver certificate"),("Maintenance","Maintenance"),("Stock","Low stock"),("PurchaseOrder","Purchase order")]
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="release3_reminder_rules")
    category=models.CharField(max_length=30, choices=CATEGORY)
    warning_days=models.PositiveSmallIntegerField(default=30)
    critical_days=models.PositiveSmallIntegerField(default=7)
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","category"], name="r3_uq_reminder_rule")]
