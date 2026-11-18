#!/usr/bin/env python3
"""
ApexFleet (myfleetapp) Theme & Layout Patch
- Backs up templates/base.html to /var/www/myfleetapp/logs/
- Replaces the <style> block in templates/base.html with scoped !important rules
  to override conflicting styles from static/css/app.css
- Restores the #123254 deep navy topbar with crisp white text
- Aligns left navigation sidebar items inline with single rotating chevrons
- Enforces myfleetapp:apache ownership (664) and restarts httpd
"""
import os
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path("/var/www/myfleetapp")
STAMP = datetime.now().strftime("%Y%m%d_%H%M%S")
BACKUP_DIR = ROOT / "logs" / f"theme_fix_backup_{STAMP}"


def main():
    base_path = ROOT / "templates/base.html"
    if not base_path.exists():
        raise SystemExit(f"ERROR: Could not find {base_path}")

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(base_path, BACKUP_DIR / "base.html")
    print(f"Backed up templates/base.html -> {BACKUP_DIR / 'base.html'}")

    html = base_path.read_text(encoding="utf-8")

    style_start = html.find("<style>")
    style_end = html.find("</style>")
    if style_start == -1 or style_end == -1:
        raise SystemExit("ABORTED: Could not locate <style>...</style> block in templates/base.html")
    style_end += len("</style>")

    clean_style = """<style>
        * { box-sizing: border-box; }

        html, body {
            margin: 0 !important;
            padding: 0 !important;
            font-family: "Segoe UI", Inter, Arial, sans-serif !important;
            background: #f1f5f9 !important;
            color: #1e293b !important;
        }

        /* --- Deep Navy Topbar (Protected against app.css overrides) --- */
        header.topbar {
            height: 54px !important;
            min-height: 54px !important;
            background: #123254 !important;
            color: #ffffff !important;
            display: flex !important;
            align-items: center !important;
            justify-content: space-between !important;
            padding: 0 18px !important;
            position: sticky !important;
            top: 0 !important;
            left: 0 !important;
            right: 0 !important;
            width: 100% !important;
            margin: 0 !important;
            border-bottom: 1px solid #0b223b !important;
            box-shadow: 0 2px 8px rgba(15, 23, 42, 0.14) !important;
            z-index: 1000 !important;
        }

        header.topbar .topbar-left,
        header.topbar .topbar-right {
            display: flex !important;
            align-items: center !important;
            gap: 14px !important;
        }

        header.topbar .brand {
            display: inline-flex !important;
            align-items: center !important;
            gap: 9px !important;
            height: auto !important;
            padding: 4px 6px !important;
            margin: 0 !important;
            background: transparent !important;
            border: 0 !important;
            color: #ffffff !important;
            text-decoration: none !important;
            font-size: 18px !important;
            font-weight: 700 !important;
        }

        header.topbar .brand img {
            width: 24px !important;
            height: 24px !important;
            display: block !important;
        }

        header.topbar .top-link {
            color: #e2e8f0 !important;
            text-decoration: none !important;
            font-size: 13px !important;
            font-weight: 500 !important;
            padding: 6px 9px !important;
            border-radius: 6px !important;
            background: transparent !important;
        }

        header.topbar .top-link:hover {
            background: rgba(255, 255, 255, 0.12) !important;
            color: #ffffff !important;
        }

        header.topbar #sidebarToggle {
            border: 1px solid rgba(255, 255, 255, 0.22) !important;
            background: rgba(255, 255, 255, 0.08) !important;
            color: #ffffff !important;
            border-radius: 6px !important;
            width: 30px !important;
            height: 30px !important;
            min-height: 30px !important;
            padding: 0 !important;
            display: inline-grid !important;
            place-items: center !important;
            cursor: pointer !important;
            font-size: 16px !important;
            line-height: 1 !important;
        }

        header.topbar #sidebarToggle:hover {
            background: rgba(255, 255, 255, 0.18) !important;
        }

        header.topbar .topbar-title {
            color: #ffffff !important;
            font-size: 15px !important;
            font-weight: 600 !important;
            letter-spacing: 0.01em !important;
        }

        /* --- Top-Right Organization & User Dropdowns --- */
        header.topbar .org-dropdown {
            position: relative !important;
        }

        header.topbar .org-dropdown > summary {
            list-style: none !important;
            cursor: pointer !important;
            color: #ffffff !important;
            background: rgba(255, 255, 255, 0.1) !important;
            border: 1px solid rgba(255, 255, 255, 0.18) !important;
            padding: 5px 11px !important;
            border-radius: 7px !important;
            font-size: 13px !important;
            font-weight: 600 !important;
            display: inline-flex !important;
            align-items: center !important;
            gap: 6px !important;
        }

        header.topbar .org-dropdown > summary:hover {
            background: rgba(255, 255, 255, 0.18) !important;
        }

        header.topbar .org-dropdown > summary::-webkit-details-marker {
            display: none !important;
        }

        header.topbar .org-dropdown-menu {
            position: absolute !important;
            right: 0 !important;
            left: auto !important;
            top: calc(100% + 8px) !important;
            min-width: 220px !important;
            padding: 6px !important;
            background: #ffffff !important;
            color: #1e293b !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 9px !important;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.22) !important;
            z-index: 1200 !important;
        }

        header.topbar .org-dropdown-item {
            display: flex !important;
            align-items: center !important;
            justify-content: space-between !important;
            width: 100% !important;
            min-height: 36px !important;
            padding: 8px 11px !important;
            margin: 2px 0 !important;
            border: 0 !important;
            border-radius: 6px !important;
            background: transparent !important;
            color: #1e293b !important;
            text-align: left !important;
            text-decoration: none !important;
            font-size: 13px !important;
            font-weight: 500 !important;
            cursor: pointer !important;
            box-shadow: none !important;
        }

        header.topbar .org-dropdown-item:hover {
            background: #eff6ff !important;
            color: #1d4ed8 !important;
        }

        header.topbar .org-dropdown-item.active {
            background: #1976d2 !important;
            color: #ffffff !important;
            font-weight: 700 !important;
        }

        header.topbar .user-summary {
            display: flex !important;
            align-items: center !important;
            gap: 8px !important;
            color: #ffffff !important;
            padding: 3px 8px !important;
        }

        header.topbar .user-avatar {
            width: 28px !important;
            height: 28px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            border-radius: 50% !important;
            background: #e2e8f0 !important;
            color: #123254 !important;
            font-weight: 700 !important;
            font-size: 13px !important;
        }

        /* --- Main Layout & Left Navigation Sidebar --- */
        .app-layout {
            display: flex !important;
            min-height: calc(100vh - 54px) !important;
            width: 100% !important;
        }

        aside#nav {
            position: relative !important;
            inset: auto !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
            min-height: calc(100vh - 54px) !important;
            flex-shrink: 0 !important;
            background: #ffffff !important;
            border-right: 1px solid #dce3ec !important;
            padding: 12px 0 !important;
            display: flex !important;
            flex-direction: column !important;
            gap: 2px !important;
            box-shadow: none !important;
            z-index: 50 !important;
            transform: none !important;
        }

        aside#nav .nav-search-wrap {
            padding: 0 10px 10px !important;
            border-bottom: 1px solid #eef2f6 !important;
            margin-bottom: 6px !important;
        }

        aside#nav #moduleNavSearch {
            width: 100% !important;
            height: 34px !important;
            min-height: 34px !important;
            padding: 6px 10px !important;
            margin: 0 !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 7px !important;
            background: #f8fafc !important;
            color: #1e293b !important;
            font-size: 13px !important;
        }

        aside#nav #moduleNavSearch:focus {
            background: #ffffff !important;
            border-color: #1976d2 !important;
            outline: none !important;
        }

        aside#nav > a.nav-link,
        aside#nav details.nav-group > summary {
            display: flex !important;
            align-items: center !important;
            justify-content: flex-start !important;
            gap: 10px !important;
            min-height: 38px !important;
            padding: 8px 12px !important;
            margin: 2px 8px !important;
            border: 0 !important;
            border-radius: 7px !important;
            background: transparent !important;
            color: #334155 !important;
            font-size: 13.5px !important;
            font-weight: 500 !important;
            text-decoration: none !important;
            white-space: nowrap !important;
            cursor: pointer !important;
            box-shadow: none !important;
        }

        aside#nav details.nav-group {
            position: relative !important;
            width: 100% !important;
        }

        aside#nav details.nav-group > summary {
            list-style: none !important;
        }

        aside#nav details.nav-group > summary::-webkit-details-marker,
        aside#nav details.nav-group > summary::before {
            content: none !important;
            display: none !important;
        }

        aside#nav details.nav-group > summary::after {
            content: "▸" !important;
            margin-left: auto !important;
            font-size: 12px !important;
            color: #64748b !important;
            transition: transform 0.18s ease !important;
            display: inline-block !important;
        }

        aside#nav details.nav-group[open] > summary::after {
            transform: rotate(90deg) !important;
        }

        aside#nav > a.nav-link:hover,
        aside#nav details.nav-group > summary:hover {
            background: #eff6ff !important;
            color: #123254 !important;
        }

        aside#nav > a.nav-link.active,
        aside#nav details.nav-group.has-active > summary {
            background: #e0edff !important;
            color: #123254 !important;
            font-weight: 600 !important;
            box-shadow: inset 3px 0 0 #1976d2 !important;
        }

        aside#nav .nav-mod-icon,
        aside#nav .nav-link > span:first-child {
            width: 18px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            flex-shrink: 0 !important;
            color: #1976d2 !important;
            font-size: 14px !important;
        }

        /* --- Inline Accordion Submenu (Overrides floating .flyout from app.css) --- */
        aside#nav details.nav-group > .flyout {
            position: static !important;
            left: auto !important;
            top: auto !important;
            min-width: 0 !important;
            width: 100% !important;
            padding: 2px 8px 6px 26px !important;
            margin: 0 !important;
            background: transparent !important;
            border: 0 !important;
            border-radius: 0 !important;
            box-shadow: none !important;
        }

        aside#nav details.nav-group[open] > .flyout,
        aside#nav details.nav-group:hover > .flyout {
            position: static !important;
            left: auto !important;
            min-width: 0 !important;
            box-shadow: none !important;
        }

        aside#nav details.nav-group:not([open]) > .flyout {
            display: none !important;
        }

        aside#nav details.nav-group[open] > .flyout {
            display: flex !important;
            flex-direction: column !important;
            gap: 2px !important;
        }

        aside#nav .flyout a {
            display: flex !important;
            align-items: center !important;
            justify-content: flex-start !important;
            gap: 9px !important;
            min-height: 34px !important;
            padding: 6px 10px !important;
            margin: 0 !important;
            border: 0 !important;
            border-radius: 6px !important;
            background: transparent !important;
            color: #475569 !important;
            font-size: 13px !important;
            font-weight: 400 !important;
            text-decoration: none !important;
            white-space: nowrap !important;
            box-shadow: none !important;
        }

        aside#nav .flyout a > span:first-child {
            width: 16px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            flex-shrink: 0 !important;
            color: #64748b !important;
            font-size: 13px !important;
        }

        aside#nav .flyout a:hover {
            background: #eff6ff !important;
            color: #123254 !important;
        }

        aside#nav .flyout a.active {
            background: #dbeafe !important;
            color: #123254 !important;
            font-weight: 600 !important;
        }

        /* --- Main Content Area --- */
        main.main-content {
            flex: 1 !important;
            min-width: 0 !important;
            width: auto !important;
            margin: 0 !important;
            padding: 22px 26px !important;
            background: #f1f5f9 !important;
        }

        .messages {
            margin-bottom: 15px !important;
        }

        .message {
            padding: 11px 15px !important;
            margin-bottom: 8px !important;
            border-radius: 7px !important;
            background: #e0f2fe !important;
            color: #075985 !important;
            border: 1px solid #bae6fd !important;
        }

        body.sidebar-collapsed aside#nav {
            display: none !important;
        }

        @media (max-width: 768px) {
            header.topbar { padding: 0 10px !important; }
            header.topbar .topbar-title { display: none !important; }
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
            }
            main.main-content {
                padding: 14px !important;
            }
        }
    </style>"""

html = html[:style_start] + clean_style + html[style_end:]
base_path.write_text(html, encoding="utf-8")
print("Updated templates/base.html with scoped theme rules.")

shutil.chown(base_path, user="myfleetapp", group="apache")
os.chmod(base_path, 0o664)
print("Set ownership (myfleetapp:apache) and permissions (664).")

subprocess.run(["systemctl", "restart", "httpd"], check=True)
print("Restarted httpd successfully. Theme fix complete!")


if __name__ == "__main__":
    main()
