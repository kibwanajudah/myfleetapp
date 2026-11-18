import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models, transaction
from django.db.models import Sum
from django.utils import timezone

class TimeStamped(models.Model):
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: abstract=True
class Organization(TimeStamped):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); name=models.CharField(max_length=150,unique=True); timezone=models.CharField(max_length=50,default="Africa/Kampala")
    def __str__(self): return self.name
class Location(TimeStamped):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="locations"); code=models.CharField(max_length=30); name=models.CharField(max_length=120)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","code"],name="uq_location_org_code")]
    def __str__(self): return f"{self.code} - {self.name}"
class Department(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=100)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","name"],name="uq_department_org_name")]
    def __str__(self): return self.name
class VehicleType(TimeStamped):
    name=models.CharField(max_length=80,unique=True)
    def __str__(self): return self.name
class Driver(TimeStamped):
    STATUS=[("Active","Active"),("Suspended","Suspended"),("Inactive","Inactive")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); employee_no=models.CharField(max_length=40); full_name=models.CharField(max_length=150); status=models.CharField(max_length=20,choices=STATUS,default="Active"); licence_no=models.CharField(max_length=60,unique=True); licence_classes=models.CharField(max_length=80,blank=True); licence_expiry=models.DateField()
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","employee_no"],name="uq_driver_org_employee")]
    def __str__(self): return f"{self.employee_no} - {self.full_name}"
class Vehicle(TimeStamped):
    STATUS=[("Active","Active"),("Unsafe","Unsafe"),("Maintenance","Maintenance"),("Disposed","Disposed")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); vehicle_type=models.ForeignKey(VehicleType,on_delete=models.PROTECT,null=True,blank=True); location=models.ForeignKey(Location,on_delete=models.PROTECT); department=models.ForeignKey(Department,on_delete=models.PROTECT,null=True,blank=True); registration_no=models.CharField(max_length=40,blank=True,null=True); vin=models.CharField(max_length=40,blank=True,null=True); make=models.CharField(max_length=80); model=models.CharField(max_length=80); model_year=models.PositiveSmallIntegerField(blank=True,null=True); status=models.CharField(max_length=30,choices=STATUS,default="Active"); current_odometer_km=models.DecimalField(max_digits=12,decimal_places=1,blank=True,null=True,validators=[MinValueValidator(0)]); current_engine_hours=models.DecimalField(max_digits=12,decimal_places=1,blank=True,null=True,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","registration_no"],condition=models.Q(registration_no__isnull=False),name="uq_vehicle_org_reg"),models.UniqueConstraint(fields=["organization","vin"],condition=models.Q(vin__isnull=False),name="uq_vehicle_org_vin")]
    def clean(self):
        if not self.registration_no and not self.vin: raise ValidationError("Enter a registration number or VIN.")
    def __str__(self): return self.registration_no or self.vin or str(self.id)
class Attachment(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); file=models.FileField(upload_to="attachments/%Y/%m/"); file_name=models.CharField(max_length=255); content_type=models.CharField(max_length=100); size_bytes=models.PositiveBigIntegerField(); uploaded_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
class VehicleDocument(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="documents"); document_type=models.CharField(max_length=40); expiry_date=models.DateField(null=True,blank=True); attachment=models.ForeignKey(Attachment,on_delete=models.PROTECT)
class VehicleAssignment(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="assignments"); driver=models.ForeignKey(Driver,on_delete=models.PROTECT); start_at=models.DateTimeField(); end_at=models.DateTimeField(null=True,blank=True)
    def clean(self):
        if self.end_at and self.end_at < self.start_at: raise ValidationError("End time cannot precede start time.")
        if VehicleAssignment.objects.exclude(pk=self.pk).filter(vehicle=self.vehicle,end_at__isnull=True).exists() and not self.end_at: raise ValidationError("Vehicle already has an active assignment.")
class MeterReading(TimeStamped):
    TYPES=[("Odometer","Odometer"),("EngineHours","Engine hours")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="meter_readings"); reading_type=models.CharField(max_length=20,choices=TYPES); reading=models.DecimalField(max_digits=12,decimal_places=1,validators=[MinValueValidator(0)]); recorded_at=models.DateTimeField(default=timezone.now); source_type=models.CharField(max_length=30,default="Manual"); source_id=models.UUIDField(null=True,blank=True); is_confirmed=models.BooleanField(default=False)

class InspectionTemplate(TimeStamped):
    TYPES=[("PreTrip","Pre-Trip"),("PreMobilisation","Pre-Mobilisation"),("Technical","Technical Checklist")];
    inspection_type=models.CharField(max_length=25,choices=TYPES,default="PreTrip");
    vehicle_type=models.ForeignKey(VehicleType,on_delete=models.PROTECT); name=models.CharField(max_length=120); version=models.PositiveIntegerField(default=1); is_published=models.BooleanField(default=False)
    class Meta: constraints=[models.UniqueConstraint(fields=["vehicle_type","name","version"],name="uq_inspection_template_version")]
    def __str__(self): return f"{self.name} v{self.version}"
class InspectionItem(TimeStamped):
    SEVERITY=[("Minor","Minor"),("Major","Major"),("Critical","Critical")]
    template=models.ForeignKey(InspectionTemplate,on_delete=models.PROTECT,related_name="items"); label=models.CharField(max_length=200); severity_on_fail=models.CharField(max_length=20,choices=SEVERITY); is_required=models.BooleanField(default=True); display_order=models.PositiveIntegerField()
    class Meta: ordering=["display_order"]
class Inspection(TimeStamped):
    TYPES=[("PreTrip","Pre-Trip"),("PreMobilisation","Pre-Mobilisation"),("Technical","Technical Checklist")]; STATUS=[("Draft","Draft"),("Submitted","Submitted"),("Reviewed","Reviewed")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); template=models.ForeignKey(InspectionTemplate,on_delete=models.PROTECT); driver=models.ForeignKey(Driver,on_delete=models.PROTECT); inspection_type=models.CharField(max_length=20,choices=TYPES); performed_at=models.DateTimeField(default=timezone.now); status=models.CharField(max_length=20,choices=STATUS,default="Draft"); meter_reading=models.ForeignKey(MeterReading,on_delete=models.PROTECT,null=True,blank=True)
    def __str__(self): return f"{self.vehicle} - {self.get_inspection_type_display()} ({self.performed_at:%Y-%m-%d})"
class InspectionResult(TimeStamped):
    RESULTS=[("Pass","Pass"),("Fail","Fail"),("NA","Not applicable")]
    inspection=models.ForeignKey(Inspection,on_delete=models.PROTECT,related_name="results"); item=models.ForeignKey(InspectionItem,on_delete=models.PROTECT); result=models.CharField(max_length=10,choices=RESULTS); comment=models.TextField(blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["inspection","item"],name="uq_inspection_result_item")]
    def clean(self):
        if self.result=="Fail" and not self.comment: raise ValidationError("A failed item requires a comment.")
class Defect(TimeStamped):
    SEVERITY=InspectionItem.SEVERITY; STATUS=[("Open","Open"),("Planned","Planned"),("Resolved","Resolved"),("Verified","Verified")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="defects"); inspection_result=models.OneToOneField(InspectionResult,on_delete=models.PROTECT,null=True,blank=True); severity=models.CharField(max_length=20,choices=SEVERITY); status=models.CharField(max_length=20,choices=STATUS,default="Open"); description=models.TextField(); reported_at=models.DateTimeField(default=timezone.now)
    def save(self,*a,**kw):
        super().save(*a,**kw)
        if self.severity=="Critical" and self.status in {"Open","Planned"}: Vehicle.objects.filter(pk=self.vehicle_id).update(status="Unsafe")

class MaintenancePlan(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="maintenance_plans"); name=models.CharField(max_length=120); interval_days=models.PositiveIntegerField(null=True,blank=True); interval_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); interval_hours=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); lead_days=models.PositiveIntegerField(default=30); lead_km=models.DecimalField(max_digits=12,decimal_places=1,default=500,validators=[MinValueValidator(0)]); last_service_date=models.DateField(null=True,blank=True); last_service_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True)
    def clean(self):
        if not any([self.interval_days,self.interval_km,self.interval_hours]): raise ValidationError("Set at least one maintenance interval.")
class ServiceReminder(TimeStamped):
    STATUS=[("DueSoon","Due soon"),("Overdue","Overdue"),("Completed","Completed")]
    maintenance_plan=models.ForeignKey(MaintenancePlan,on_delete=models.PROTECT,related_name="reminders"); status=models.CharField(max_length=20,choices=STATUS); due_date=models.DateField(null=True,blank=True); due_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True); generated_at=models.DateTimeField(default=timezone.now)
    class Meta: constraints=[models.UniqueConstraint(fields=["maintenance_plan","status"],condition=models.Q(status__in=["DueSoon","Overdue"]),name="uq_active_service_reminder")]
class Vendor(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=150); status=models.CharField(max_length=20,default="Active")
    def __str__(self): return self.name
class WorkOrder(TimeStamped):
    STATUS=[("Draft","Draft"),("Open","Open"),("InProgress","In progress"),("PendingApproval","Pending approval"),("Completed","Completed"),("Verified","Verified"),("Cancelled","Cancelled")]; ORIGIN=[("Defect","Defect"),("PM","Preventive maintenance"),("Manual","Manual")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="work_orders"); work_order_no=models.CharField(max_length=30,editable=False); origin_type=models.CharField(max_length=20,choices=ORIGIN,default="Manual"); status=models.CharField(max_length=25,choices=STATUS,default="Draft"); description=models.TextField(); assigned_user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True); vendor=models.ForeignKey(Vendor,on_delete=models.PROTECT,null=True,blank=True); opened_at=models.DateTimeField(default=timezone.now); completed_at=models.DateTimeField(null=True,blank=True); verified_at=models.DateTimeField(null=True,blank=True); currency=models.CharField(max_length=3,default="UGX"); estimated_cost=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)]); requested_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True,related_name="requested_work_orders")
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","work_order_no"],name="uq_wo_org_no")]
    def save(self,*a,**kw):
        if not self.work_order_no:
            prefix=timezone.now().strftime("WO-%Y%m"); last=WorkOrder.objects.filter(organization=self.organization,work_order_no__startswith=prefix).order_by("work_order_no").last(); seq=int(last.work_order_no.rsplit("-",1)[-1])+1 if last else 1; self.work_order_no=f"{prefix}-{seq:05d}"
        super().save(*a,**kw)
    @property
    def editable(self): return self.status not in {"Completed","Verified","Cancelled"}
    @property
    def actual_cost(self):
        labour=sum(x.hours*x.hourly_rate for x in self.labour.all()); parts=sum(x.quantity*x.unit_cost for x in self.parts.all()); other=self.costs.aggregate(v=Sum("amount"))["v"] or 0; return Decimal(labour+parts+other).quantize(Decimal("0.1"))
    def __str__(self): return self.work_order_no
class WorkOrderTask(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="tasks"); defect=models.ForeignKey(Defect,on_delete=models.PROTECT,null=True,blank=True); description=models.TextField(); status=models.CharField(max_length=20,default="Open")
class WorkOrderLabour(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="labour"); technician=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True); hours=models.DecimalField(max_digits=8,decimal_places=2,validators=[MinValueValidator(0)]); hourly_rate=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
class WorkOrderCost(TimeStamped):
    TYPES=[("External","External"),("Miscellaneous","Miscellaneous")]
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="costs"); cost_type=models.CharField(max_length=20,choices=TYPES); description=models.CharField(max_length=200); amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
class ApprovalRule(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); min_amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); required_group=models.ForeignKey("auth.Group",on_delete=models.PROTECT)
class WorkOrderApproval(TimeStamped):
    DECISIONS=[("Approved","Approved"),("Rejected","Rejected")]
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="approvals"); approver=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); decision=models.CharField(max_length=15,choices=DECISIONS); decided_at=models.DateTimeField(default=timezone.now); note=models.TextField(blank=True)
    def clean(self):
        if self.work_order.requested_by_id==self.approver_id: raise ValidationError("A requester cannot approve their own work order.")
class VehicleDowntime(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,null=True,blank=True); started_at=models.DateTimeField(); ended_at=models.DateTimeField(null=True,blank=True); reason=models.CharField(max_length=200)

class FuelStation(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=120); location=models.CharField(max_length=180,blank=True)
    def __str__(self): return self.name
class FuelCard(TimeStamped):
    card_no_masked=models.CharField(max_length=30,unique=True); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,null=True,blank=True); status=models.CharField(max_length=20,default="Active")
    def __str__(self): return self.card_no_masked
class FuelImportBatch(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); source_file=models.FileField(upload_to="fuel_imports/%Y/%m/"); status=models.CharField(max_length=20,default="Pending"); imported_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); row_count=models.PositiveIntegerField(default=0); error_count=models.PositiveIntegerField(default=0); reversed_at=models.DateTimeField(null=True,blank=True)
class FuelTransaction(TimeStamped):
    VALIDATION=[("Pending","Pending"),("Confirmed","Confirmed"),("Exception","Exception")]
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); external_ref=models.CharField(max_length=100,null=True,blank=True); import_batch=models.ForeignKey(FuelImportBatch,on_delete=models.PROTECT,null=True,blank=True); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); driver=models.ForeignKey(Driver,on_delete=models.PROTECT,null=True,blank=True); fuel_card=models.ForeignKey(FuelCard,on_delete=models.PROTECT,null=True,blank=True); station=models.ForeignKey(FuelStation,on_delete=models.PROTECT,null=True,blank=True); transaction_at=models.DateTimeField(); fuel_type=models.CharField(max_length=20); litres=models.DecimalField(max_digits=12,decimal_places=3,validators=[MinValueValidator(Decimal("0.001"))]); unit_price=models.DecimalField(max_digits=18,decimal_places=4,validators=[MinValueValidator(0)]); total_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); odometer_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); validation_status=models.CharField(max_length=20,choices=VALIDATION,default="Pending")
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","external_ref"],condition=models.Q(external_ref__isnull=False),name="uq_fuel_org_ref")]
    def clean(self):
        if self.odometer_km is not None and self.vehicle.current_odometer_km is not None and self.odometer_km < self.vehicle.current_odometer_km: self.validation_status="Exception"
    @property
    def km_per_litre(self): return None if not self.litres else None
class FuelException(TimeStamped):
    STATUS=[("Open","Open"),("Resolved","Resolved"),("Dismissed","Dismissed")]
    fuel_transaction=models.ForeignKey(FuelTransaction,on_delete=models.PROTECT,related_name="exceptions"); rule_code=models.CharField(max_length=40); status=models.CharField(max_length=20,choices=STATUS,default="Open"); resolution_note=models.TextField(blank=True)

class InventoryItem(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); item_code=models.CharField(max_length=50); description=models.CharField(max_length=200); unit_of_measure=models.CharField(max_length=20); reorder_level=models.DecimalField(max_digits=12,decimal_places=2,default=0,validators=[MinValueValidator(0)]); standard_cost=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","item_code"],name="uq_item_org_code")]
    def __str__(self): return f"{self.item_code} - {self.description}"
class StockLocation(TimeStamped):
    location=models.ForeignKey(Location,on_delete=models.PROTECT); name=models.CharField(max_length=100)
    def __str__(self): return f"{self.location.code} - {self.name}"
class StockMovement(TimeStamped):
    TYPES=[("Receipt","Receipt"),("Issue","Issue"),("Transfer","Transfer"),("Return","Return"),("Adjustment","Adjustment")]
    item=models.ForeignKey(InventoryItem,on_delete=models.PROTECT,related_name="movements"); stock_location=models.ForeignKey(StockLocation,on_delete=models.PROTECT); movement_type=models.CharField(max_length=20,choices=TYPES); quantity=models.DecimalField(max_digits=12,decimal_places=2); unit_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,null=True,blank=True); occurred_at=models.DateTimeField(default=timezone.now); note=models.CharField(max_length=200,blank=True)
    def clean(self):
        if self.quantity==0: raise ValidationError("Quantity cannot be zero.")
        if self.movement_type=="Issue" and not self.work_order: raise ValidationError("A work-order issue must reference a work order.")
        balance=StockMovement.objects.filter(item=self.item,stock_location=self.stock_location).exclude(pk=self.pk).aggregate(v=Sum("quantity"))["v"] or 0
        if balance+self.quantity < 0: raise ValidationError("Insufficient stock.")
class WorkOrderPart(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="parts"); item=models.ForeignKey(InventoryItem,on_delete=models.PROTECT); quantity=models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(Decimal("0.01"))]); unit_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); stock_movement=models.OneToOneField(StockMovement,on_delete=models.PROTECT)
class Notification(TimeStamped):
    STATUS=[("Pending","Pending"),("Sent","Sent"),("Read","Read"),("Failed","Failed")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); type=models.CharField(max_length=40); payload=models.JSONField(default=dict); status=models.CharField(max_length=20,choices=STATUS,default="Pending")
class AuditLog(models.Model):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); actor_user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True); entity_type=models.CharField(max_length=80); entity_id=models.UUIDField(null=True,blank=True); action=models.CharField(max_length=40); old_values=models.JSONField(null=True,blank=True); new_values=models.JSONField(null=True,blank=True); occurred_at=models.DateTimeField(default=timezone.now,editable=False)
    class Meta: ordering=["-occurred_at"]
class BackupRun(TimeStamped):
    STATUS=[("Started","Started"),("Succeeded","Succeeded"),("Failed","Failed")]
    started_at=models.DateTimeField(); completed_at=models.DateTimeField(null=True,blank=True); status=models.CharField(max_length=20,choices=STATUS); file_path=models.CharField(max_length=500); size_bytes=models.PositiveBigIntegerField(default=0); restore_tested_at=models.DateTimeField(null=True,blank=True)

class UserProfile(TimeStamped):
    ROLES = [("TenantAdmin", "Tenant Admin"), ("Manager", "Fleet Manager"), ("Operator", "Operator")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="profile")
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="members")
    role = models.CharField(max_length=20, choices=ROLES, default="Operator")
    def __str__(self): return f"{self.user.username} ({self.organization.name})"




class OrganizationRole(TimeStamped):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="roles")
    name = models.CharField(max_length=80)
    description = models.CharField(max_length=200, blank=True)
    allowed_modules = models.CharField(max_length=250, default="all", blank=True)
    can_create = models.BooleanField(default=True, verbose_name="Can Create Records")
    can_edit = models.BooleanField(default=True, verbose_name="Can Edit Records")
    can_approve = models.BooleanField(default=False, verbose_name="Can Approve Journeys & Work Orders")
    can_import_export = models.BooleanField(default=True, verbose_name="Can Upload & Export CSV")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "name"], name="uq_org_role_name")]

    def __str__(self):
        return f"{self.name} ({self.organization.name})"


class OrganizationMembership(TimeStamped):
    ROLES = [("Admin", "Tenant Admin"), ("Manager", "Fleet Manager"), ("Operator", "Operator")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="org_memberships")
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="memberships")
    role = models.CharField(max_length=20, choices=ROLES, default="Operator")
    custom_role = models.ForeignKey("OrganizationRole", on_delete=models.SET_NULL, null=True, blank=True, related_name="members", help_text="Optional custom role overriding default module & action permissions")
    is_default = models.BooleanField(default=True)
    allowed_modules = models.CharField(max_length=250, blank=True, default="all", help_text="Comma-separated module keys (e.g. vehicle,driver,inspection,defect,maintenance,workorder,journey,fuel,item,movement,reports) or 'all'")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "organization"], name="uq_user_org_membership")]

    def __str__(self):
        return f"{self.user} @ {self.organization} ({self.role})"


class JourneyPlan(TimeStamped):
    STATUS = [
        ("Draft", "Draft"),
        ("Submitted", "Pending Approval"),
        ("Approved", "Approved / Ready"),
        ("InTransit", "In Transit"),
        ("Completed", "Completed / Arrived"),
        ("Rejected", "Rejected / Hold"),
    ]
    RISK = [("Low", "Low Risk"), ("Medium", "Medium Risk"), ("High", "High Risk")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    journey_no = models.CharField(max_length=30, editable=False)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="journeys")
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name="journeys")
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    waypoints = models.CharField(max_length=250, blank=True)
    purpose = models.CharField(max_length=200)
    planned_departure = models.DateTimeField()
    estimated_arrival = models.DateTimeField()
    actual_arrival = models.DateTimeField(null=True, blank=True)
    passenger_count = models.PositiveSmallIntegerField(default=0)
    cargo_description = models.CharField(max_length=200, blank=True)
    risk_level = models.CharField(max_length=15, choices=RISK, default="Low")
    night_driving_approved = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS, default="Submitted")
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True, related_name="approved_journeys")
    supervisor_notes = models.TextField(blank=True)

    # Pre-Departure Driver Road Safety Questionnaire (8 Mandatory Checks)
    q_rested_fit = models.BooleanField(default=False, verbose_name="Had at least 7 hours of rest in the last 24h and fit to drive?")
    q_no_alcohol_meds = models.BooleanField(default=False, verbose_name="Free from alcohol, drugs, or drowsy medication?")
    q_permit_valid = models.BooleanField(default=False, verbose_name="Carrying valid driving permit for this vehicle class?")
    q_pretrip_done = models.BooleanField(default=False, verbose_name="Completed vehicle pre-trip inspection with no critical defects?")
    q_seatbelts_cargo = models.BooleanField(default=False, verbose_name="All seatbelts functional and cargo/luggage properly secured?")
    q_route_weather_briefed = models.BooleanField(default=False, verbose_name="Briefed on route blackspots, speed limits, and weather conditions?")
    q_ivms_comms_working = models.BooleanField(default=False, verbose_name="IVMS / panic button / phone communication active and charged?")
    q_no_unauthorized_passengers = models.BooleanField(default=False, verbose_name="Committed to zero unauthorized passengers and zero phone use while driving?")
    driver_declaration_notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "journey_no"], name="uq_journey_org_no")]

    def save(self, *a, **kw):
        if not self.journey_no:
            prefix = timezone.now().strftime("JMP-%Y%m")
            last = JourneyPlan.objects.filter(organization=self.organization, journey_no__startswith=prefix).order_by("journey_no").last()
            seq = int(last.journey_no.rsplit("-", 1)[-1]) + 1 if last else 1
            self.journey_no = f"{prefix}-{seq:05d}"
        super().save(*a, **kw)

    @property
    def safety_score(self):
        checks = [
            self.q_rested_fit, self.q_no_alcohol_meds, self.q_permit_valid,
            self.q_pretrip_done, self.q_seatbelts_cargo, self.q_route_weather_briefed,
            self.q_ivms_comms_working, self.q_no_unauthorized_passengers,
        ]
        return sum(1 for c in checks if c)

    def __str__(self):
        return f"{self.journey_no} | {self.vehicle} ({self.origin} → {self.destination})"


class Customer(TimeStamped):
    STATUS = [("Active", "Active"), ("Inactive", "Inactive")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    customer_code = models.CharField(max_length=30)
    name = models.CharField(max_length=150)
    contact_person = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=250, blank=True)
    tax_id = models.CharField(max_length=60, blank=True, verbose_name="TIN / Tax ID")
    payment_terms = models.CharField(max_length=60, default="Net 30 Days", blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="Active")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "customer_code"], name="uq_customer_org_code")]

    def __str__(self):
        return f"{self.customer_code} - {self.name}"


class TransportOrder(TimeStamped):
    STATUS = [
        ("Draft", "Draft"),
        ("Confirmed", "Confirmed"),
        ("Dispatched", "Dispatched"),
        ("Delivered", "Delivered"),
        ("Invoiced", "Invoiced"),
        ("Cancelled", "Cancelled"),
    ]
    SERVICE_TYPE = [
        ("Cargo", "Cargo / Freight Haulage"),
        ("Passenger", "Staff / Passenger Shuttle"),
        ("Dedicated", "Dedicated Vehicle Hire"),
        ("Project", "Site / Project Logistics"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    order_no = models.CharField(max_length=30, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="orders")
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE, default="Cargo")
    reference_po = models.CharField(max_length=80, blank=True, verbose_name="Client PO / LPO Ref")
    pickup_location = models.CharField(max_length=150)
    dropoff_location = models.CharField(max_length=150)
    cargo_details = models.TextField(blank=True, verbose_name="Cargo / Passenger Details")
    weight_tonnes = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    scheduled_pickup = models.DateTimeField()
    scheduled_delivery = models.DateTimeField(null=True, blank=True)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, null=True, blank=True, related_name="orders")
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, null=True, blank=True, related_name="orders")
    journey_plan = models.ForeignKey(JourneyPlan, on_delete=models.SET_NULL, null=True, blank=True, related_name="orders")
    currency = models.CharField(max_length=3, default="UGX")
    quoted_amount = models.DecimalField(max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=STATUS, default="Confirmed")
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "order_no"], name="uq_order_org_no")]

    def save(self, *a, **kw):
        if not self.order_no:
            prefix = timezone.now().strftime("ORD-%Y%m")
            last = TransportOrder.objects.filter(organization=self.organization, order_no__startswith=prefix).order_by("order_no").last()
            seq = int(last.order_no.rsplit("-", 1)[-1]) + 1 if last else 1
            self.order_no = f"{prefix}-{seq:05d}"
        super().save(*a, **kw)

    @property
    def editable(self): return self.status not in {"Dispatched", "Delivered", "Invoiced", "Cancelled"}

    def __str__(self):
        return f"{self.order_no} | {self.customer.name} ({self.pickup_location} → {self.dropoff_location})"


class NavigationItem(TimeStamped):
    MODULE_GROUPS = [
        ("assets", "Fleet Assets"),
        ("safety", "Safety & Maintenance"),
        ("operations", "Operations"),
        ("cost", "Cost & Inventory"),
    ]
    module_key = models.CharField(max_length=30, unique=True)
    label = models.CharField(max_length=80)
    url_path = models.CharField(max_length=120)
    group = models.CharField(max_length=20, choices=MODULE_GROUPS, default="operations")
    display_order = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["group", "display_order", "label"]

    def __str__(self):
        return f"{self.label} ({self.get_group_display()})"

class StatusHistory(TimeStamped):
    ENTITY_TYPES = [("workorder", "Work Order"), ("order", "Customer Order")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    entity_type = models.CharField(max_length=20, choices=ENTITY_TYPES)
    entity_id = models.CharField(max_length=64, db_index=True)
    reference_no = models.CharField(max_length=50, blank=True)
    from_status = models.CharField(max_length=30, blank=True)
    to_status = models.CharField(max_length=30)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    note = models.CharField(max_length=250, blank=True)
    class Meta:
        ordering = ["-created_at"]
    def __str__(self):
        return f"{self.reference_no}: {self.from_status or 'New'} -> {self.to_status}"

class SavedReport(TimeStamped):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    title = models.CharField(max_length=120)
    report_type = models.CharField(max_length=40)
    status_filter = models.CharField(max_length=40, blank=True)
    date_from = models.DateField(null=True, blank=True)
    date_to = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} ({self.report_type})"

class ActiveUserSession(TimeStamped):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="active_session")
    session_key = models.CharField(max_length=64, db_index=True)
    browser_hash = models.CharField(max_length=64)

    def __str__(self):
        return f"{self.user} ({self.session_key[:8]}...)"

class DriverCertificate(TimeStamped):
    CERT_TYPES = [
        ("DrivingLicence", "Driving Licence / Permit"),
        ("DefensiveDriving", "Defensive Driving Certificate (DDC)"),
        ("MedicalFitness", "Medical Fitness Certificate"),
        ("SiteInduction", "Site / Client Safety Induction"),
        ("Hazmat", "Hazardous Goods / Dangerous Cargo Permit"),
        ("FirstAid", "First Aid & Fire Safety Certificate"),
        ("Other", "Other Required Certificate"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name="certificates")
    certificate_type = models.CharField(max_length=30, choices=CERT_TYPES)
    custom_title = models.CharField(max_length=120, blank=True, help_text="Specify title if 'Other' or additional details")
    certificate_no = models.CharField(max_length=80)
    issuing_authority = models.CharField(max_length=120, blank=True)
    issued_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField()
    document_file = models.FileField(upload_to="driver_certificates/%Y/%m/", null=True, blank=True)
    notes = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["expiry_date"]

    @property
    def is_expired(self):
        return self.expiry_date < timezone.localdate()

    def __str__(self):
        label = self.custom_title if self.certificate_type == "Other" and self.custom_title else self.get_certificate_type_display()
        return f"{label} ({self.certificate_no}) - Exp: {self.expiry_date}"

class VehicleCertificate(TimeStamped):
    CERT_TYPES = [
        ("InsuranceComprehensive", "Comprehensive Motor Insurance"),
        ("InsuranceThirdParty", "Motor Third-Party (MTP) Insurance"),
        ("Roadworthiness", "URA / MoWT Roadworthiness Sticker"),
        ("TechnicalInspection", "Annual Technical Inspection Certificate"),
        ("GoodsInTransit", "Goods-in-Transit / PSV / Commercial Permit"),
        ("FireExtinguisher", "Fire Extinguisher & Safety Calibration"),
        ("Other", "Other Required Vehicle Certificate"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="certificates")
    certificate_type = models.CharField(max_length=35, choices=CERT_TYPES)
    custom_title = models.CharField(max_length=120, blank=True)
    certificate_no = models.CharField(max_length=80)
    issuing_authority = models.CharField(max_length=120, blank=True)
    issued_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField()
    document_file = models.FileField(upload_to="vehicle_certificates/%Y/%m/", null=True, blank=True)
    notes = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["expiry_date"]

    def __str__(self):
        label = self.custom_title if self.certificate_type == "Other" and self.custom_title else self.get_certificate_type_display()
        return f"{self.vehicle} - {label} ({self.certificate_no})"
