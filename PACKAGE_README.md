# ApexFleet deployment package

This package was reconstructed from `apexfleet_full_export.md` and includes the All Organizations workspace fix.

## Deploy

```bash
unzip ApexFleet_All_Organizations_20261118.zip
cd apexfleet_package
sudo ./deploy_apexfleet.sh
```

The deployment script preserves `.env`, `.venv`, `media/`, `logs/`, and production data. It backs up the existing code, applies migrations, runs Django checks, collects static files, validates Apache configuration, and restarts `httpd`.

## Login workspace selection

The login page includes **All Organizations (Superusers only)**. The server authorizes this option using Django's `user.is_superuser`; staff users and ordinary users cannot use it.
