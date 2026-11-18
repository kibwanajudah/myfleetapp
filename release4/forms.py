from django import forms
from .models import *
class StyledForm(forms.ModelForm):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        for f in self.fields.values(): f.widget.attrs.setdefault("class","form-control")
class WorkshopForm(StyledForm):
    class Meta:model=Workshop;exclude=["organization"]
class ServiceBayForm(StyledForm):
    class Meta:model=ServiceBay;fields="__all__"
class TechnicianProfileForm(StyledForm):
    class Meta:model=TechnicianProfile;exclude=["organization"]
class BayBookingForm(StyledForm):
    class Meta:model=BayBooking;exclude=["organization"];widgets={"starts_at":forms.DateTimeInput(attrs={"type":"datetime-local"}),"ends_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class CostCentreForm(StyledForm):
    class Meta:model=CostCentre;exclude=["organization"]
class FleetBudgetForm(StyledForm):
    class Meta:model=FleetBudget;exclude=["organization"]
class SupplierInvoiceForm(StyledForm):
    class Meta:model=SupplierInvoice;exclude=["organization","approved_by"];widgets={"invoice_date":forms.DateInput(attrs={"type":"date"}),"due_date":forms.DateInput(attrs={"type":"date"})}
