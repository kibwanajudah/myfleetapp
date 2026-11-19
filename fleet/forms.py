from django import forms
from .models import *
class StyledModelForm(forms.ModelForm):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        for f in self.fields.values(): f.widget.attrs.setdefault("class","form-control")
class VehicleForm(StyledModelForm):
    class Meta: model=Vehicle; exclude=["created_at","updated_at"]
class DriverForm(StyledModelForm):
    class Meta: model=Driver; exclude=["created_at","updated_at"]; widgets={"licence_expiry":forms.DateInput(attrs={"type":"date"})}
class WorkOrderForm(StyledModelForm):
    class Meta:
        model = WorkOrder
        exclude = ["work_order_no","created_at","updated_at","completed_at","verified_at","requested_by"]
        labels = {"assigned_user": "Assigned Mechanic(s)"}
        help_texts = {"assigned_user": "Select an active technician or mechanic registered for this organization."}

    def __init__(self, *args, organization=None, **kwargs):
        super().__init__(*args, **kwargs)
        org = organization or getattr(self.instance, "organization", None)
        field = self.fields.get("assigned_user")
        if field is not None:
            # WorkOrder retains its existing user FK for compatibility. Choices are
            # restricted to active Release 4 Technician records for the selected tenant.
            from django.contrib.auth import get_user_model
            from release4.models import TechnicianProfile
            User = get_user_model()
            technician_fields = {f.name for f in TechnicianProfile._meta.fields}
            tech_qs = TechnicianProfile.objects.all()
            if org is not None:
                if "organization" in technician_fields:
                    tech_qs = tech_qs.filter(organization=org)
                elif "workshop" in technician_fields:
                    tech_qs = tech_qs.filter(workshop__organization=org)
            if "active" in technician_fields:
                tech_qs = tech_qs.filter(active=True)
            elif "is_active" in technician_fields:
                tech_qs = tech_qs.filter(is_active=True)
            user_field = "user" if "user" in technician_fields else None
            if not user_field:
                field.queryset = User.objects.none()
                field.help_text = "Technician records must be linked to user accounts before assignment."
            else:
                user_ids = tech_qs.exclude(**{f"{user_field}__isnull": True}).values_list(f"{user_field}_id", flat=True)
                field.queryset = User.objects.filter(pk__in=user_ids, is_active=True).order_by("first_name", "last_name", "username")
                field.empty_label = "Select mechanic / technician"

    def clean(self):
        data=super().clean()
        if self.instance.pk and not self.instance.editable:
            raise forms.ValidationError("Closed work orders cannot be edited.")
        return data
class InspectionForm(StyledModelForm):
    class Meta: model=Inspection; exclude=["created_at","updated_at"]; widgets={"performed_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class DefectForm(StyledModelForm):
    class Meta: model=Defect; exclude=["created_at","updated_at","reported_at"]
class MaintenancePlanForm(StyledModelForm):
    class Meta: model=MaintenancePlan; exclude=["created_at","updated_at"]
class FuelTransactionForm(StyledModelForm):
    class Meta: model=FuelTransaction; exclude=["created_at","updated_at","import_batch"]; widgets={"transaction_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class InventoryItemForm(StyledModelForm):
    class Meta: model=InventoryItem; exclude=["created_at","updated_at"]
class StockMovementForm(StyledModelForm):
    class Meta: model=StockMovement; exclude=["created_at","updated_at"]; widgets={"occurred_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}

from .models import JourneyPlan
class JourneyPlanForm(forms.ModelForm):
    class Meta:
        model = JourneyPlan
        exclude = ['organization', 'journey_no']


from .models import Customer, TransportOrder

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "customer_code", "name", "status",
            "contact_person", "phone", "email",
            "tax_id", "payment_terms", "address",
        ]
        widgets = {
            "customer_code": forms.TextInput(attrs={"placeholder": "e.g. CUST-001"}),
            "name": forms.TextInput(attrs={"placeholder": "e.g. TotalEnergies EP Uganda"}),
            "contact_person": forms.TextInput(attrs={"placeholder": "Logistics Coordinator Name"}),
            "phone": forms.TextInput(attrs={"placeholder": "+256772000000"}),
            "email": forms.EmailInput(attrs={"placeholder": "logistics@client.co.ug"}),
            "tax_id": forms.TextInput(attrs={"placeholder": "URA TIN Number"}),
            "payment_terms": forms.TextInput(attrs={"placeholder": "Net 30 Days"}),
            "address": forms.TextInput(attrs={"placeholder": "Plot / Street, Kampala"}),
        }


class TransportOrderForm(forms.ModelForm):
    class Meta:
        model = TransportOrder
        fields = [
            "customer", "service_type", "status",
            "reference_po", "pickup_location", "dropoff_location",
            "scheduled_pickup", "scheduled_delivery",
            "vehicle", "driver", "journey_plan",
            "weight_tonnes", "currency", "quoted_amount",
            "cargo_details", "notes",
        ]
        widgets = {
            "reference_po": forms.TextInput(attrs={"placeholder": "Client LPO / Call-off No."}),
            "pickup_location": forms.TextInput(attrs={"placeholder": "e.g. Kampala Industrial Area"}),
            "dropoff_location": forms.TextInput(attrs={"placeholder": "e.g. Tilenga CPF - Buliisa"}),
            "scheduled_pickup": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "scheduled_delivery": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "weight_tonnes": forms.NumberInput(attrs={"step": "0.01", "placeholder": "e.g. 12.50"}),
            "currency": forms.TextInput(attrs={"placeholder": "UGX"}),
            "quoted_amount": forms.NumberInput(attrs={"step": "0.01", "placeholder": "0.00"}),
            "cargo_details": forms.Textarea(attrs={"rows": 2, "placeholder": "Describe cargo, equipment, or passenger manifest..."}),
            "notes": forms.Textarea(attrs={"rows": 2, "placeholder": "Special handling or gate pass instructions..."}),
        }


from decimal import Decimal as _Dec
from django import forms as _f

_orig_modelform_init = _f.ModelForm.__init__
def _patched_modelform_init(self, *args, **kwargs):
    _orig_modelform_init(self, *args, **kwargs)
    for name, field in self.fields.items():
        if isinstance(field, _f.DecimalField):
            field.decimal_places = 1
            field.widget.attrs.setdefault("step", "0.1")
            val = self.initial.get(name)
            if isinstance(val, _Dec):
                self.initial[name] = f"{val:.1f}"

_f.ModelForm.__init__ = _patched_modelform_init

from django.core.exceptions import ValidationError as _ValErr
from django.utils import timezone as _tz

LOCKED_ON_EDIT = {
    "Vehicle": ["registration_no", "vin"],
    "Driver": ["employee_no", "licence_no"],
    "Customer": ["customer_code"],
    "InventoryItem": ["item_code"],
    "FuelTransaction": ["external_ref", "vehicle"],
    "StockMovement": ["item", "movement_type", "quantity"],
    "TransportOrder": ["customer"],
    "WorkOrder": ["vehicle", "origin_type"],
}

_prev_init = _f.ModelForm.__init__
def _strict_modelform_init(self, *args, **kwargs):
    _prev_init(self, *args, **kwargs)
    model_name = self._meta.model.__name__
    if getattr(self.instance, "pk", None) and not getattr(self.instance._state, "adding", True):
        for fname in LOCKED_ON_EDIT.get(model_name, []):
            if fname in self.fields:
                self.fields[fname].disabled = True
                self.fields[fname].help_text = "Locked after creation for audit integrity."

_f.ModelForm.__init__ = _strict_modelform_init

# Enforce cross-field validation on Vehicle, Driver, and TransportOrder
def _clean_vehicle_form(self):
    cleaned = super(VehicleForm, self).clean()
    reg = (cleaned.get("registration_no") or "").strip().upper()
    vin = (cleaned.get("vin") or "").strip().upper()
    if reg:
        cleaned["registration_no"] = " ".join(reg.split())
    if vin:
        cleaned["vin"] = vin
    if not cleaned.get("registration_no") and not cleaned.get("vin"):
        raise _ValErr("You must enter either a Registration Number or a Chassis VIN.")
    odo = cleaned.get("current_odometer_km")
    if getattr(self.instance, "pk", None) and odo is not None and self.instance.current_odometer_km is not None:
        if odo < self.instance.current_odometer_km:
            raise _ValErr(f"Odometer ({odo:,.1f} km) cannot be lower than the previous reading ({self.instance.current_odometer_km:,.1f} km).")
    return cleaned

def _clean_driver_form(self):
    cleaned = super(DriverForm, self).clean()
    exp = cleaned.get("licence_expiry")
    if exp and not getattr(self.instance, "pk", None) and exp < _tz.localdate():
        raise _ValErr("Cannot register a new driver with an already expired driving permit.")
    return cleaned

def _clean_order_form(self):
    cleaned = super(TransportOrderForm, self).clean()
    p_up = cleaned.get("scheduled_pickup")
    d_off = cleaned.get("scheduled_delivery")
    if p_up and d_off and d_off < p_up:
        raise _ValErr("Scheduled delivery time cannot be earlier than scheduled pickup time.")
    return cleaned

VehicleForm.clean = _clean_vehicle_form
DriverForm.clean = _clean_driver_form
TransportOrderForm.clean = _clean_order_form


_prev_strict_init = _f.ModelForm.__init__
def _no_draft_rollback_init(self, *args, **kwargs):
    _prev_strict_init(self, *args, **kwargs)
    inst = getattr(self, "instance", None)
    if getattr(inst, "pk", None) and not getattr(inst._state, "adding", True) and "status" in self.fields:
        cur_status = getattr(inst, "status", "")
        if cur_status and cur_status != "Draft":
            self.fields["status"].choices = [
                (val, lbl) for val, lbl in self.fields["status"].choices if val != "Draft"
            ]

_f.ModelForm.__init__ = _no_draft_rollback_init

class TenantMechanicWorkOrderForm(WorkOrderForm):
    assigned_mechanics=forms.ModelMultipleChoiceField(
        queryset=None, required=False, label="Assigned Mechanic(s)",
        help_text="Select one or more active technicians registered for the selected organization.",
        widget=forms.SelectMultiple(attrs={"size":"6"}),
    )
    class Meta(WorkOrderForm.Meta):
        labels={**getattr(WorkOrderForm.Meta,"labels",{}),"assigned_user":"Legacy assigned user"}
    def __init__(self,*args,organization=None,**kwargs):
        super().__init__(*args,**kwargs)
        from release4.models import TechnicianProfile,WorkOrderTechnicianAssignment
        org=organization or getattr(self.instance,"organization",None)
        qs=TechnicianProfile.objects.filter(active=True,user__is_active=True).select_related("user")
        self.fields["assigned_mechanics"].queryset=qs.filter(organization=org) if org else qs.none()
        if self.instance and self.instance.pk:
            self.fields["assigned_mechanics"].initial=WorkOrderTechnicianAssignment.objects.filter(work_order=self.instance,active=True).values_list("technician_id",flat=True)
        self.fields.pop("assigned_user",None)

# Replace the CONFIG-imported symbol without changing other forms.
WorkOrderForm=TenantMechanicWorkOrderForm
