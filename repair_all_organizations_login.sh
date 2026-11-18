#!/usr/bin/env bash
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
APP="/var/www/myfleetapp"
STAMP="$(date +%Y%m%d_%H%M%S)"
[[ $EUID -eq 0 ]] || { echo "Run with sudo." >&2; exit 1; }
for file in fleet/tenancy.py templates/base.html templates/registration/login.html; do
  cp -a "$APP/$file" "$APP/$file.bak_$STAMP"
  install -o myfleetapp -g apache -m 640 "$SRC/$file" "$APP/$file"
done
cd "$APP"
sudo -u myfleetapp .venv/bin/python manage.py check
sudo -u myfleetapp .venv/bin/python manage.py collectstatic --noinput
restorecon -RF "$APP" 2>/dev/null || true
httpd -t
systemctl restart httpd
systemctl --no-pager --full status httpd | sed -n '1,14p'
echo "Repair applied. Backups end with .bak_$STAMP"
