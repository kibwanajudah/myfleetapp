# ApexFleet (`myfleetapp`) — UI & Tenancy Handoff Specification

## Environment & Stack
- **Framework:** Django (`/var/www/myfleetapp`)
- **Server:** Fedora Linux + Apache (`httpd`) + `.venv`
- **Primary Template:** `/var/www/myfleetapp/templates/base.html`

## Core Functional Requirements
1. **Organization Switcher (`switch_organization`):**
   - Top-right dropdown in `<header class="topbar">` must submit `POST` to `{% url 'switch_organization' %}` with `name="organization_id"`.
   - Superusers must have an **`All Organizations`** button (`value="all"`) plus individual organization buttons (`value="{{ o.pk }}"`).
2. **Procurement Access (`release3/views.py` & `fleet/tenancy.py`):**
   - `"procurement"` must remain in `ALL_MODULES` in `fleet/tenancy.py`.
   - Under `All Organizations`, Procurement routes (`/procurement/records/vendors/`) must fall back cleanly instead of raising `403 Forbidden`.
3. **Left Navigation Pane (`#nav`) Redesign:**
   - Remove duplicate left `›` pseudo-elements so group headers (**Fleet Assets**, **Safety & Maintenance**, **Operations**, **Cost & Inventory**) stay on a single line with a rotating right chevron (`▸`).
   - Display crisp icons next to **Dashboard**, every top-level module group (`grp.key`), and every submenu link (`it.module_key`).
   - Support live filtering via `#moduleNavSearch` and sidebar collapse via `#sidebarToggle`.

## Deployment Checklist
- Backup `templates/base.html` before modifying.
- Set ownership to `myfleetapp:apache` and permissions to `664`.
- Run `collectstatic --noinput` and `sudo systemctl restart httpd`.
