# ApexFleet — Project Context & AI Handoff Guide

## 1. Environment & Infrastructure
- **Application Name:** ApexFleet (Django + PostgreSQL on Fedora Linux LAMP stack)
- **App Directory:** `/var/www/myfleetapp` (Virtualenv: `/var/www/myfleetapp/.venv`)
- **Web Server:** Apache `httpd` + `mod_wsgi` (`/etc/httpd/conf.d/00-myfleetapp.conf`, Port `8020`, WSGI user `myfleetapp:apache`)
- **Access URLs:**
  - Local: `http://myfleetapp.local`
  - LAN IP: `http://10.185.77`
- **Database:** PostgreSQL (`myfleetapp` / user `myfleetapp_user`), Timezone: `Africa/Kampala` (EAT), Currency: `UGX`
- **Static Files:** WhiteNoise (`CompressedManifestStaticFilesStorage`) — always run `sudo -u myfleetapp .venv/bin/python manage.py collectstatic --noinput` and `sudo systemctl restart httpd` after CSS/JS edits.

## 2. Core Modules & Architecture (`fleet/`)
- **Multi-Tenancy (`fleet/tenancy.py`):**
  - Users select their `Organization` at `/accounts/login/` (`TenantLoginView`).
  - Only admin users (`is_superuser` / `is_staff`) can switch organizations via the sidebar switcher (`switch-org/`).
  - All views, forms, reports, and dashboards scope data strictly to `request.org`.
- **Navigation & Permissions (`NavigationItem`, `OrganizationRole`, `OrganizationMembership`):**
  - Four sidebar groups (`Fleet Assets`, `Safety & Maintenance`, `Operations`, `Cost & Inventory`) with right-hand flyouts (`.flyout` in `static/css/app.css`).
  - Admins can move pages between module groups in `/admin/fleet/navigationitem/` and assign per-role module/action permissions (`can_create`, `can_edit`, `can_approve`, `can_import_export`) in `/admin/fleet/organizationrole/`.
  - Unauthorized modules are completely hidden from users.
- **Fleet & Operations Modules:**
  - **Assets:** `Vehicle`, `Driver`, `MeterReading` (supports MiX Telematics CSV batch upload via `fleet/batch_import.py`).
  - **Safety & Maintenance:** `Inspection` (14-point interactive DVIR checklist + spreadsheet CSV import), `Defect` (Critical defects auto-flag Vehicle as `Unsafe`), `MaintenancePlan`, `ServiceReminder`, `WorkOrder`.
  - **Operations:** `Customer`, `TransportOrder` (Orders & Dispatch), `JourneyPlan` (includes mandatory 8-point Pre-Departure Driver Road Safety Questionnaire).
  - **Cost & Inventory:** `FuelTransaction`, `InventoryItem`, `StockMovement`, and `SavedReport` (`fleet/report_engine.py` for unlimited custom reports & presets).

## 3. Strict Business & UI Rules (Do Not Break)
- **No Cascaded Deletions:** All foreign keys use `on_delete=models.PROTECT`. Deletion requires confirmation (`confirm_delete.html`) and is restricted to admins/approvers.
- **Status Progression & Locking:**
  - `WorkOrder` and `TransportOrder` track transitions in `StatusHistory` and `AuditLog`.
  - Once submitted past `Draft`, orders/work orders cannot revert to `Draft`.
  - `WorkOrder` locks once `Completed`/`Verified`/`Cancelled`; `TransportOrder` locks once completed (`Delivered`/`Invoiced`/`Cancelled`).
- **Number Formatting:** All decimal figures across dashboards, reports, detail sheets, and forms format to **1 decimal place** with comma separators (`|fmt1`).
- **UI Conventions:**
  - Crisp inline SVG icons (`btn-symbol`) for `Add`, `Upload CSV`, `Export CSV`, `Back`, `Edit`, `Delete`, and `Print / Save PDF`.
  - `Quick Action` top-bar button uses text (no symbol).
  - Printable A4 sheets (`detail.html`, `reports.html`) feature the **ApexFleet** executive letterhead and auto-fill the logged-in user's name under *Prepared / Submitted By*.
