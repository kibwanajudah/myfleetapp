import uuid
from .models import AuditLog


def _serialize_instance(obj):
    data = {}
    for f in obj._meta.fields:
        if f.name in {"created_at", "updated_at"}:
            continue
        val = getattr(obj, f.name)
        data[f.name] = str(val) if val is not None else None
    return data


def _to_uuid_or_namespace(pk):
    try:
        return uuid.UUID(str(pk))
    except (ValueError, TypeError):
        return uuid.uuid5(uuid.NAMESPACE_DNS, f"apexfleet-{pk}")


def record_audit(request, obj, action, old_values=None, new_values=None):
    org = getattr(request, "org", None) or getattr(obj, "organization", None)
    if not org and hasattr(obj, "vehicle") and getattr(obj.vehicle, "organization_id", None):
        org = obj.vehicle.organization
    if not org and hasattr(obj, "driver") and getattr(obj.driver, "organization_id", None):
        org = obj.driver.organization
    if not org and hasattr(obj, "item") and getattr(obj.item, "organization_id", None):
        org = obj.item.organization
    if not org:
        return
    AuditLog.objects.create(
        organization=org,
        actor_user=request.user if getattr(request, "user", None) and request.user.is_authenticated else None,
        entity_type=obj.__class__.__name__,
        entity_id=_to_uuid_or_namespace(obj.pk),
        action=action,
        old_values=old_values or {},
        new_values=new_values if new_values is not None else _serialize_instance(obj),
    )
