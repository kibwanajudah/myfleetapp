# ApexFleet Fedora LAMP Security Update

This package keeps HTTP on port 8020 so the local server is not locked out before TLS is configured. It adds strict production secret handling, 12-character password validation, secure session defaults, upload limits, CSP and browser security headers, tenant login throttling, environment-controlled admin URL, PostgreSQL connection timeouts, hardened Apache/mod_wsgi settings, executable-upload blocking, `.env` permissions, SELinux labels, `collectstatic`, Apache validation and restart.

## Before deployment

Ensure `/var/www/myfleetapp/.env` contains a strong `DJANGO_SECRET_KEY`. Generate one with:

```bash
sudo -u myfleetapp /var/www/myfleetapp/.venv/bin/python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Keep these values until HTTPS is configured:

```text
DJANGO_SECURE_COOKIES=False
DJANGO_SECURE_SSL_REDIRECT=False
DJANGO_HSTS_SECONDS=0
```

After HTTPS works, change the trusted origins to `https://`, then enable secure cookies and redirect. Start HSTS at 300 seconds.

## Important limitation

The built-in login throttle uses Django's local-memory cache. With two mod_wsgi processes, each process keeps its own counter. It still slows password guessing but is not a substitute for a shared Redis cache, Apache rate limiting, or Microsoft Entra ID MFA.
