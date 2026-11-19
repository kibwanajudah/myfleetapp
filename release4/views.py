from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Sum
from django.shortcuts import get_object_or_404,redirect,render
from django.utils import timezone
from .forms import *
from .models import *

def org(request, *, write=False):
    value=getattr(request,"org",None)
    aggregate=getattr(request,"is_all_orgs",False)
    if write and (aggregate or value is None):
        raise PermissionDenied("All Organizations is read-only. Select one organization before changing Workshop records.")
    if value is None and not aggregate:
        raise PermissionDenied("Select an organization to use Workshop.")
    return value

def can(request,action="view"):
    if request.user.is_superuser or request.user.is_staff:return True
    return action=="view" or bool(getattr(request,"perms",{}).get({"create":"can_create","edit":"can_edit","approve":"can_approve"}.get(action,"can_edit")))

CONFIG={"workshops":(Workshop,WorkshopForm,"Workshops"),"bays":(ServiceBay,ServiceBayForm,"Service bays"),"technicians":(TechnicianProfile,TechnicianProfileForm,"Technicians"),"bookings":(BayBooking,BayBookingForm,"Bay bookings"),"cost-centres":(CostCentre,CostCentreForm,"Cost centres"),"budgets":(FleetBudget,FleetBudgetForm,"Fleet budgets"),"invoices":(SupplierInvoice,SupplierInvoiceForm,"Supplier invoices")}
def scope(model,o):
    names={f.name for f in model._meta.fields}
    if o is None:return model.objects.all()
    if "organization" in names:return model.objects.filter(organization=o)
    if "workshop" in names:return model.objects.filter(workshop__organization=o)
    return model.objects.none()

@login_required
def dashboard(request):
    o=org(request); now=timezone.now(); month_start=now.date().replace(day=1)
    inv=SupplierInvoice.objects.filter(organization=o) if o else SupplierInvoice.objects.all(); budgets=FleetBudget.objects.filter(organization=o,fiscal_year=now.year) if o else FleetBudget.objects.filter(fiscal_year=now.year)
    return render(request,"release4/dashboard.html",{"title":"Workshops & Budgets","workshops":scope(Workshop,o).filter(active=True).count(),"active_bookings":scope(BayBooking,o).filter(status__in=["Confirmed","InProgress"]).count(),"invoice_exceptions":inv.filter(status="Exception").count(),"budget_total":budgets.aggregate(v=Sum("amount"))["v"] or 0,"recent_bookings":scope(BayBooking,o).select_related("bay","work_order")[:8],"recent_invoices":inv.select_related("vendor")[:8]})
@login_required
def records(request,kind):
    if kind not in CONFIG:raise PermissionDenied
    model,form,title=CONFIG[kind]
    return render(request,"release4/list.html",{"title":title,"kind":kind,"rows":scope(model,org(request))[:250]})
@login_required
def edit(request,kind,pk=None):
    if kind not in CONFIG:raise PermissionDenied
    if not can(request,"edit" if pk else "create"):raise PermissionDenied
    model,klass,title=CONFIG[kind];o=org(request,write=True);obj=get_object_or_404(scope(model,o),pk=pk) if pk else None;form=klass(request.POST or None,instance=obj)
    if form.is_valid():
        row=form.save(commit=False)
        if hasattr(row,"organization_id") and not row.organization_id:row.organization=o
        row.full_clean();row.save();messages.success(request,f"{title[:-1]} saved.");return redirect("release4_records",kind=kind)
    return render(request,"release4/form.html",{"title":f"{'Edit' if obj else 'New'} {title[:-1]}","kind":kind,"form":form})
@login_required
def approve_invoice(request,pk):
    if request.method!="POST" or not can(request,"approve"):raise PermissionDenied
    invoice=get_object_or_404(SupplierInvoice,organization=org(request,write=True),pk=pk)
    if invoice.status not in {"Matched","Exception"}:raise PermissionDenied("Only matched or reviewed exception invoices can be approved.")
    invoice.status="Approved";invoice.approved_by=request.user;invoice.full_clean();invoice.save(update_fields=["status","approved_by","updated_at"]);messages.success(request,f"Invoice {invoice.invoice_no} approved.");return redirect("release4_records",kind="invoices")
