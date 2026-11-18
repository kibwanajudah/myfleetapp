# FleetNexus LAMP deployment package

A Django/PostgreSQL fleet-management MVP for Fedora Apache (`httpd` + `mod_wsgi`). It implements responsive dashboard, authentication, vehicles, drivers, automatically numbered work orders, non-editable completed/verified/cancelled work orders, validation, admin, static assets and PostgreSQL storage.

## Deploy
1. Copy this package to the Fedora server.
2. Run: `chmod +x deploy_fleetnexus_lamp.sh`
3. Run: `sudo ./deploy_fleetnexus_lamp.sh`
4. Add `127.0.0.1 local.fleetnexus.com` to the client hosts file.
5. Browse to `http://local.fleetnexus.com:8010`.

The deployment script prompts for database password and Django admin credentials. Review `.env`, firewall and SELinux policy before production use.
