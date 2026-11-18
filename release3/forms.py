from django import forms
from .models import Tyre, TyreFitment, TyreInspection, PurchaseRequest, PurchaseRequestLine, PurchaseOrder, GoodsReceipt, VendorProfile, ReminderRule

class StyledForm(forms.ModelForm):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values(): field.widget.attrs.setdefault("class","form-control")

class TyreForm(StyledForm):
    class Meta: model=Tyre; exclude=["organization"]
class TyreFitmentForm(StyledForm):
    class Meta: model=TyreFitment; fields="__all__"; widgets={"fitted_at":forms.DateInput(attrs={"type":"date"}),"removed_at":forms.DateInput(attrs={"type":"date"})}
class TyreInspectionForm(StyledForm):
    class Meta: model=TyreInspection; exclude=["inspected_by"]; widgets={"inspected_at":forms.DateInput(attrs={"type":"date"})}
class PurchaseRequestForm(StyledForm):
    class Meta: model=PurchaseRequest; exclude=["organization","requested_by","approved_by"]; widgets={"required_by":forms.DateInput(attrs={"type":"date"})}
class PurchaseRequestLineForm(StyledForm):
    class Meta: model=PurchaseRequestLine; exclude=["request"]
class PurchaseOrderForm(StyledForm):
    class Meta: model=PurchaseOrder; exclude=["organization"]; widgets={"ordered_at":forms.DateInput(attrs={"type":"date"}),"expected_at":forms.DateInput(attrs={"type":"date"})}
class GoodsReceiptForm(StyledForm):
    class Meta: model=GoodsReceipt; exclude=["organization","received_by"]; widgets={"received_at":forms.DateInput(attrs={"type":"date"})}
class VendorProfileForm(StyledForm):
    class Meta: model=VendorProfile; fields="__all__"
class ReminderRuleForm(StyledForm):
    class Meta: model=ReminderRule; exclude=["organization"]
