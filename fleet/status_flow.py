from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from .models import StatusHistory

WORKORDER_FLOW = ["Draft", "Open", "InProgress", "PendingApproval", "Completed", "Verified"]
ORDER_FLOW = ["Draft", "Confirmed", "Dispatched", "Delivered", "Invoiced"]

def log_status_change(org, kind, obj, old_status, new_status, user, note=""):
    if kind not in {"workorder", "order"} or old_status == new_status:
        return
    ref = getattr(obj, "work_order_no", None) or getattr(obj, "order_no", str(obj.pk))
    StatusHistory.objects.create(
        organization=org or obj.organization, entity_type=kind, entity_id=str(obj.pk),
        reference_no=ref, from_status=old_status or "", to_status=new_status,
        changed_by=user if getattr(user, "is_authenticated", False) else None, note=note[:250],
    )

def get_progress_context(kind, obj):
    flow = WORKORDER_FLOW if kind == "workorder" else (ORDER_FLOW if kind == "order" else None)
    if not flow:
        return {"status_steps": [], "next_status": None, "status_history": None, "status_choices": []}
    cur = flow.index(obj.status) if obj.status in flow else -1
    steps = [(st, "done" if i < cur else ("current" if i == cur else "upcoming")) for i, st in enumerate(flow)]
    nxt = flow[cur + 1] if 0 <= cur < len(flow) - 1 else None
    hist = StatusHistory.objects.filter(entity_type=kind, entity_id=str(obj.pk)).select_related("changed_by")
    choices = list(obj.STATUS)
    if getattr(obj, "status", "") != "Draft":
        choices = [(v, l) for v, l in choices if v != "Draft"]
    return {"status_steps": steps, "next_status": nxt, "status_history": hist, "status_choices": choices}
