# ApexFleet Complete Updated Codebase

Combines the backend security/tenancy corrections with the elegant responsive UI refresh. Existing migrations, application modules, templates, assets and Apache configuration are included.

Deployment intentionally preserves `myfleetapp:apache`, runs Django checks, detects missing migrations, applies migrations, runs `collectstatic`, restores SELinux contexts, validates Apache, and restarts `httpd`.

Preserve the production `.env`, `.venv`, `media/`, and `logs/` when copying this package into `/var/www/myfleetapp`.


## 2026-11-18 - Superuser All Organizations login
- Added All Organizations to login workspace selection.
- Enforced `is_superuser` validation server-side.
- Fixed middleware session loading to prevent fallback to a default organization.
- Kept staff and ordinary users scoped to one authorized organization.
- Disabled quick-create actions in aggregate workspace mode.
