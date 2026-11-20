"""Compatibility module.

The active tenant middleware is ``fleet.tenancy.TenantMiddleware`` as configured
in ``config.settings``. Keep this import alias for older integrations without
maintaining a second, conflicting implementation.
"""
from .tenancy import TenantMiddleware

__all__ = ["TenantMiddleware"]
