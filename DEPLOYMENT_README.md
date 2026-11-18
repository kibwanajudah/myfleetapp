# ApexFleet full deployment package

## Deploy on Fedora

```bash
unzip ApexFleet_Full_Deployment_500_Fixes_20261118.zip
cd apexfleet_deployment_package
sudo ./deploy_apexfleet_full.sh
```

The installer preserves `.env`, `.venv`, `media/`, `logs/`, and PostgreSQL data. It backs up the current code, applies the comprehensive 500-error hardening patch, validates migrations, runs migrations, collects static assets, restores SELinux contexts, validates Apache, and restarts `httpd`.

All Organizations is an aggregate read-only workspace. Select one organization before creating, editing, importing, deleting, approving, or changing record status.
