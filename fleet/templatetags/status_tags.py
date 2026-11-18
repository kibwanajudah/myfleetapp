from django import template

register = template.Library()

BADGE_MAP = {
    "active": "badge-green",
    "available": "badge-green",
    "completed": "badge-green",
    "verified": "badge-green",
    "delivered": "badge-green",
    "approved": "badge-green",
    "confirmed": "badge-green",
    "inprogress": "badge-blue",
    "dispatched": "badge-blue",
    "intransit": "badge-blue",
    "invoiced": "badge-purple",
    "pendingapproval": "badge-amber",
    "submitted": "badge-amber",
    "duesoon": "badge-amber",
    "maintenance": "badge-amber",
    "planned": "badge-amber",
    "unsafe": "badge-red",
    "overdue": "badge-red",
    "rejected": "badge-red",
    "cancelled": "badge-red",
    "suspended": "badge-red",
    "critical": "badge-red",
    "major": "badge-red",
    "fail": "badge-red",
    "failed": "badge-red",
    "warning": "badge-red",
    "pass": "badge-green",
    "passed": "badge-green",
    "na": "badge-gray",
}

@register.filter
def status_badge(val):
    if not val:
        return "badge-gray"
    key = str(val).strip().lower().replace(" ", "")
    return BADGE_MAP.get(key, "badge-gray")

from decimal import Decimal, InvalidOperation

@register.filter
def fmt1(val):
    if val is None or val == "":
        return "0.0"
    try:
        d = Decimal(str(val))
        return f"{d:,.1f}"
    except (InvalidOperation, ValueError, TypeError):
        return val
