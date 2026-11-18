#!/usr/bin/env bash
set -euo pipefail
SRC_DIR="$(cd "$(dirname "$0")" && pwd)"
APP_DIR="/var/www/myfleetapp"
STAMP="$(date +%Y%m%d_%H%M%S)"
[[ $EUID -eq 0 ]] || { echo "Run with sudo." >&2; exit 1; }
id myfleetapp >/dev/null 2>&1 || { echo "System user myfleetapp does not exist." >&2; exit 1; }
[[ -d "$APP_DIR" ]] || mkdir -p "$APP_DIR"
mkdir -p "/var/backups/apexfleet/$STAMP"
for item in .env .venv media logs; do
  [[ -e "$APP_DIR/$item" ]] && cp -a "$APP_DIR/$item" "/var/backups/apexfleet/$STAMP/"
done
if [[ -f "$APP_DIR/manage.py" ]]; then
  tar -C "$APP_DIR" --exclude=.env --exclude=.venv --exclude=media --exclude=logs --exclude=staticfiles -czf "/var/backups/apexfleet/$STAMP/code_before_update.tar.gz" .
fi
rsync -a --delete   --exclude=.env --exclude=.venv --exclude=media --exclude=logs --exclude=staticfiles   --exclude=deploy_apexfleet.sh --exclude=PACKAGE_MANIFEST.txt   "$SRC_DIR/" "$APP_DIR/"
chown -R myfleetapp:apache "$APP_DIR"
find "$APP_DIR" -type d -exec chmod 750 {} +
find "$APP_DIR" -type f -exec chmod 640 {} +
chmod 750 "$APP_DIR/manage.py"
cd "$APP_DIR"
[[ -x .venv/bin/python ]] || { echo "Missing $APP_DIR/.venv/bin/python" >&2; exit 1; }
sudo -u myfleetapp .venv/bin/python manage.py check
sudo -u myfleetapp .venv/bin/python manage.py migrate --noinput
sudo -u myfleetapp .venv/bin/python manage.py collectstatic --noinput
if command -v restorecon >/dev/null 2>&1; then restorecon -RF "$APP_DIR" || true; fi
httpd -t
systemctl restart httpd
systemctl --no-pager --full status httpd | sed -n '1,14p'
echo "ApexFleet deployed. Backup: /var/backups/apexfleet/$STAMP"
