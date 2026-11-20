# ApexFleet (`myfleetapp`) — Complete Repository & LAMP Server Bundle
- **Exported:** 2026-11-20_08-51-09
- **Server:** Fedora Linux LAMP (`httpd` + `mod_wsgi` + PostgreSQL + Python `.venv`)
- **App Path:** `/var/www/myfleetapp` (Owner: `myfleetapp:apache`, Permissions: `664`)
- **Current Git Commit (`HEAD`):** `af607afe615d31935bf94bc0e97b7b8e8f27c29f`

## Git Status
```text
On branch master
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	00-fleetnexus-listen.conf
	00-fleetnexus.conf
	00-fleetops.conf
	00-myfleetapp.conf

nothing added to commit but untracked files present (use "git add" to track)
```

## Git Log (Last 20 Commits)
```text
af607af Update PROJECT_CONTEXT.md with complete codebase and system specification
dc9098b Commit updated app.css and apexfleet_shell.js and ignore patch scripts
a59823b Move shell JS to static/js/apexfleet_shell.js and fix + New, Save, Delete, and Toggle
4acde0b Direct + New to current module form and activate Save only when form is populated
48e3942 Make + New and Upload direct module action buttons without dropdowns
c91fc58 Fix balanced endif tags in header, hide CRUD on Dashboard, and land on Dashboard after login
f7af599 Remove leaked JS text and unify validation, Save, Delete, and Excel export
9f535f6 Add global form data validation and activate Save and Delete header buttons
d014b58 Collapse entire navigation pane and expand workspace to full width on toggle
b5e22be Move Upload to header, remove duplicate list buttons, and enable right-click Excel export on data pages
88bd0ff Update header buttons, Upload menu, and right-click Excel export
efcddb7 Fix template tag causing 500 error in base.html
fbbafe3 Fix header buttons, add Upload menu, and enable right-click Excel export
572cd34 Add explicit inline onclick handlers for Toggle, Save, and Delete buttons
d70d31b Place ApexFleet next to icon in nav pane and fix Toggle, Save, and Delete buttons
3d14b77 Remove duplicate toggle after Delete and activate single toggle before + New
8742206 Move ApexFleet brand into navigation pane and place toggle button before + New
a87fdaf Restore ApexFleet brand to top-left of header and remove sidebar toggle arrows
85cdbcf Move ApexFleet brand header into top of full-height navigation pane
f992b8d Place ApexFleet brand right before New button in topbar
```

## Included File Manifest (104 files, including all migrations & `static/js/apexfleet_shell.js`)
```text
00-fleetnexus-listen.conf
00-fleetnexus.conf
00-fleetops.conf
00-myfleetapp.conf
PACKAGE_MANIFEST.txt
deploy_apexfleet.sh
fix_theme_base.py
fix_theme_base_v2.py
manage.py
repair_all_organizations_login.sh
requirements.txt
config/__init__.py
config/apache_wsgi.py
config/settings.py
config/urls.py
config/wsgi.py
fleet/__init__.py
fleet/admin.py
fleet/apps.py
fleet/audit.py
fleet/batch_import.py
fleet/driver_certs.py
fleet/forms.py
fleet/inspection_import.py
fleet/middleware.py
fleet/models.py
fleet/report_engine.py
fleet/security.py
fleet/session_guard.py
fleet/status_flow.py
fleet/tenancy.py
fleet/urls.py
fleet/validators.py
fleet/vehicle_certs.py
fleet/views.py
fleet/management/__init__.py
fleet/management/commands/__init__.py
fleet/management/commands/seed_apexfleet_demo.py
fleet/migrations/0001_initial.py
fleet/migrations/0002_userprofile.py
fleet/migrations/0003_organizationmembership.py
fleet/migrations/0004_journeyplan.py
fleet/migrations/0005_organizationmembership_allowed_modules.py
fleet/migrations/0006_customer_transportorder_and_more.py
fleet/migrations/0007_navigationitem.py
fleet/migrations/0008_organizationrole_organizationmembership_custom_role_and_more.py
fleet/migrations/0009_statushistory.py
fleet/migrations/0010_alter_fuelexception_fuel_transaction_and_more.py
fleet/migrations/0011_savedreport.py
fleet/migrations/0012_activeusersession.py
fleet/migrations/0013_inspectiontemplate_inspection_type_and_more.py
fleet/migrations/0014_drivercertificate.py
fleet/migrations/0015_vehiclecertificate.py
fleet/migrations/__init__.py
fleet/templatetags/__init__.py
fleet/templatetags/status_tags.py
release3/__init__.py
release3/admin.py
release3/apps.py
release3/forms.py
release3/models.py
release3/urls.py
release3/views.py
release3/migrations/0001_initial.py
release3/migrations/__init__.py
release3/static/release3/release3.css
release3/templates/release3/dashboard.html
release3/templates/release3/form.html
release3/templates/release3/list.html
release4/__init__.py
release4/admin.py
release4/apps.py
release4/forms.py
release4/models.py
release4/urls.py
release4/views.py
release4/migrations/0001_initial.py
release4/migrations/0002_workordertechnicianassignment.py
release4/migrations/__init__.py
release4/static/release4/release4.css
release4/templates/release4/dashboard.html
release4/templates/release4/form.html
release4/templates/release4/list.html
static/css/app.css
static/js/app.js
templates/base.html
templates/admin/base_site.html
templates/admin/index.html
templates/fleet/_audit_trail.html
templates/fleet/_status_timeline.html
templates/fleet/_status_tracker.html
templates/fleet/batch_upload.html
templates/fleet/confirm_delete.html
templates/fleet/dashboard.html
templates/fleet/detail.html
templates/fleet/driver_certificates.html
templates/fleet/form.html
templates/fleet/inspection_form.html
templates/fleet/journey_form.html
templates/fleet/list.html
templates/fleet/module_list.html
templates/fleet/reports.html
templates/fleet/vehicle_certificates.html
templates/registration/login.html
```

---
## Apache Virtual-Host Configurations
### `/etc/httpd/conf.d/00-fleetnexus-listen.conf`
```apache
Listen 8010

```
### `/etc/httpd/conf.d/00-fleetnexus.conf`
```apache
# Listen 8010 is already defined elsewhere
<VirtualHost *:8010>
    ServerName fleetnexus.com
    DocumentRoot /var/www/fleetnexus/staticfiles

    Alias /static/ /var/www/fleetnexus/staticfiles/
    Alias /media/ /var/www/fleetnexus/media/

    WSGIDaemonProcess fleetnexus user=fleetnexus group=apache python-home=/var/www/fleetnexus/.venv python-path=/var/www/fleetnexus processes=2 threads=15
    WSGIProcessGroup fleetnexus
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/fleetnexus/config/apache_wsgi.py

    <Directory /var/www/fleetnexus/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/fleetnexus/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/fleetnexus/media>
        Options -Indexes
        Require all granted
    </Directory>

    ErrorLog /var/www/fleetnexus/logs/fleetnexus_error.log
    CustomLog /var/www/fleetnexus/logs/fleetnexus_access.log combined
</VirtualHost>

```
### `/etc/httpd/conf.d/00-fleetops.conf`
```apache
<VirtualHost *:80>
    ServerName fleet.local
    ServerAlias localhost 127.0.0.1
    WSGIDaemonProcess fleetops python-home=/var/www/fleetops/.venv python-path=/var/www/fleetops processes=3 threads=5
    WSGIProcessGroup fleetops
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/fleetops/config/apache_wsgi.py
    Alias /static/ /var/www/fleetops/staticfiles/
    Alias /media/ /var/www/fleetops/media/
    <Directory /var/www/fleetops/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/fleetops/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/fleetops/media>
        Options -Indexes
        Require all granted
    </Directory>
    ErrorLog /var/log/httpd/fleetops-error.log
    CustomLog /var/log/httpd/fleetops-access.log combined
</VirtualHost>

```
### `/etc/httpd/conf.d/00-myfleetapp.conf`
```apache
Listen 8020
<VirtualHost *:8020>
    ServerName myfleetapp.local
    DocumentRoot /var/www/myfleetapp/staticfiles

    Alias /static/ /var/www/myfleetapp/staticfiles/
    Alias /media/ /var/www/myfleetapp/media/

    WSGIDaemonProcess myfleetapp user=myfleetapp group=apache python-home=/var/www/myfleetapp/.venv python-path=/var/www/myfleetapp processes=2 threads=15
    WSGIProcessGroup myfleetapp
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/myfleetapp/config/apache_wsgi.py

    <Directory /var/www/myfleetapp/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/myfleetapp/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/myfleetapp/media>
        Options -Indexes
        Require all granted
    </Directory>

    ErrorLog /var/www/myfleetapp/logs/myfleetapp_error.log
    CustomLog /var/www/myfleetapp/logs/myfleetapp_access.log combined
</VirtualHost>

```


---
## All Repository Source Files
### `00-fleetnexus-listen.conf`
```conf
Listen 8010

```

### `00-fleetnexus.conf`
```conf
# Listen 8010 is already defined elsewhere
<VirtualHost *:8010>
    ServerName fleetnexus.com
    DocumentRoot /var/www/fleetnexus/staticfiles

    Alias /static/ /var/www/fleetnexus/staticfiles/
    Alias /media/ /var/www/fleetnexus/media/

    WSGIDaemonProcess fleetnexus user=fleetnexus group=apache python-home=/var/www/fleetnexus/.venv python-path=/var/www/fleetnexus processes=2 threads=15
    WSGIProcessGroup fleetnexus
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/fleetnexus/config/apache_wsgi.py

    <Directory /var/www/fleetnexus/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/fleetnexus/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/fleetnexus/media>
        Options -Indexes
        Require all granted
    </Directory>

    ErrorLog /var/www/fleetnexus/logs/fleetnexus_error.log
    CustomLog /var/www/fleetnexus/logs/fleetnexus_access.log combined
</VirtualHost>

```

### `00-fleetops.conf`
```conf
<VirtualHost *:80>
    ServerName fleet.local
    ServerAlias localhost 127.0.0.1
    WSGIDaemonProcess fleetops python-home=/var/www/fleetops/.venv python-path=/var/www/fleetops processes=3 threads=5
    WSGIProcessGroup fleetops
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/fleetops/config/apache_wsgi.py
    Alias /static/ /var/www/fleetops/staticfiles/
    Alias /media/ /var/www/fleetops/media/
    <Directory /var/www/fleetops/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/fleetops/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/fleetops/media>
        Options -Indexes
        Require all granted
    </Directory>
    ErrorLog /var/log/httpd/fleetops-error.log
    CustomLog /var/log/httpd/fleetops-access.log combined
</VirtualHost>

```

### `00-myfleetapp.conf`
```conf
Listen 8020
<VirtualHost *:8020>
    ServerName myfleetapp.local
    DocumentRoot /var/www/myfleetapp/staticfiles

    Alias /static/ /var/www/myfleetapp/staticfiles/
    Alias /media/ /var/www/myfleetapp/media/

    WSGIDaemonProcess myfleetapp user=myfleetapp group=apache python-home=/var/www/myfleetapp/.venv python-path=/var/www/myfleetapp processes=2 threads=15
    WSGIProcessGroup myfleetapp
    WSGIApplicationGroup %{GLOBAL}
    WSGIScriptAlias / /var/www/myfleetapp/config/apache_wsgi.py

    <Directory /var/www/myfleetapp/config>
        <Files apache_wsgi.py>
            Require all granted
        </Files>
    </Directory>

    <Directory /var/www/myfleetapp/staticfiles>
        Options -Indexes
        Require all granted
    </Directory>

    <Directory /var/www/myfleetapp/media>
        Options -Indexes
        Require all granted
    </Directory>

    ErrorLog /var/www/myfleetapp/logs/myfleetapp_error.log
    CustomLog /var/www/myfleetapp/logs/myfleetapp_access.log combined
</VirtualHost>

```

### `PACKAGE_MANIFEST.txt`
```txt
166ee1ededc03fbff053388679ddf420395f359fdd43964ea81ce54251ef7872  COMPACT_UPDATE.md
ac9f752a47a73df0c20fc8878120fd2bf243c87799625321b4736a1e53231f90  ICON_SPACING_FIX.md
9a7476d64f22fdc844259a62a8b5ef3cb6e494161a8eb1de341ac5cca57a4caa  LIVE_SEARCH.md
db9a8c7701f49219f80ff71ee62cb15fb69f53faece5c5f8ab12d4416d936205  PACKAGE_README.md
e70d004ddaced22650dfb6b13f6b1c331203778aa127181e7ab18c324154bed0  PROJECT_CONTEXT.md
25e5b89792b729f3e112ec6a01d61164f212523f8f2a4e15ee20265fc6fc8684  README.md
d4d4975265d688c2c2b3c01ed10c75f5692b11fc5b16c33dcbb5d64bd8c9d6a9  RELEASE_NOTES.md
3c39d0dd56263e53b87d3ebf46532d521ed1829c183f5ab06b80224112a5f97a  SECURITY_UPDATE.md
d1e6869830355300d77117ab3c1a1c0561c4a569764cca3268f0138de830895a  THEME.md
cd2ef79178216bc78944dd888d7b72d5556c28eeeb0c087a0df0425a22e1d650  UPDATE_NOTES.md
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  config/__init__.py
65469ee1b0d07f1013bd12135d3d59ae694f6209b70fb64ae1fe84e330a2a400  config/apache_wsgi.py
5b404014c5361ca0601f6c95e35a8c4b818429f634a2f25a0ddae39bbe09cdeb  config/settings.py
c8e58c260855b07270159aecf9d23eea451c1700f45540e4b3b7ec2e1e4090fd  config/urls.py
b1f9774e8be3c7ca3907108519d9a436389027fb9484c2cddd97939fc989ad5d  config/wsgi.py
17eb5ef89c16f2ba81733d3a1949b464ac202a8cb3d9dd1c5750ca2f38ae4b61  deploy_apexfleet.sh
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  fleet/__init__.py
1f01d24b64f27e135ead36bc3671c75315dc78a8b04766052e58b6f287f327f6  fleet/admin.py
e4ba684a2d6081bd54fa0369d14f4045d8f28cee38b5e5790489e969ffae722b  fleet/apps.py
fba63926162ceb000c9f32fb10f4c11cf22b168d37c3ac53598c148d116dfdf9  fleet/audit.py
7fd28b435164862b87af333ba988fb310c395d7924a50673ad9533917f16451d  fleet/batch_import.py
0b81e8d25526adc5efcdacc62a5dbc5d5883cb8bdbcc07680101945f43e784c9  fleet/driver_certs.py
bfc76fd823efa59ab14697c75df96dda8ce8e3e8ca1ce3ecb32d6dafaa80a3e8  fleet/forms.py
c89c1b1612f1cd4c0e134814a61eaea3764474837dca0a7bdb61f0d840bd916d  fleet/inspection_import.py
610941b58438f4fe3c64b8e14b262e3ecff6aa69c1069997dcff43e99b748aca  fleet/middleware.py
18fee31cb245b3c09dbfbb81bc06c3c9b8c18a551f9e1c163a9cfc688c584546  fleet/migrations/0001_initial.py
041138ebdf8d7a288b20b694d79a1205bbd2dca9b5b920f8c64848608a015143  fleet/migrations/0002_userprofile.py
d690093c7f63c2e69e5e3766e9f6941d8f18a97599a7cd9ff86fcc41468b7595  fleet/migrations/0003_organizationmembership.py
1e1c4f891bf918835cf9057bf9a2d8fe9b8a095f859d9c4cefe78d67c4838e02  fleet/migrations/0004_journeyplan.py
9443f5ebbea6cd370c5586d9713486d336b1d41ba7271a446761d6754cdebb01  fleet/migrations/0005_organizationmembership_allowed_modules.py
ab79aa122afe44a61150f55b539a1f9c8ca59ca14dd889046f4972b8430dcbd0  fleet/migrations/0006_customer_transportorder_and_more.py
3a11350082955163ac00a035748c8b249d6f0923a6ef08609d6caa8e09735a58  fleet/migrations/0007_navigationitem.py
35066af9382e7bcd9f3bdb53669047f03b279587e0a2d3f133a8b6fb3f01cb5f  fleet/migrations/0008_organizationrole_organizationmembership_custom_role_and_more.py
68ee7e54a45749865a7989431e0285b43b9749c530d3c2dd11074ca18861251b  fleet/migrations/0009_statushistory.py
3fde8781f1cb51b828aaafa8b5b99eadfedaf4de7138018fe97a83cf359dae1c  fleet/migrations/0010_alter_fuelexception_fuel_transaction_and_more.py
1669a725ffd68d0f047bb4377cca856979c0f312b7d119eda4d20d4122aa2e9d  fleet/migrations/0011_savedreport.py
f904c8c4f5a14df5c921a4cd5aa0c33f1d1a620d02df96be92c87aa6b7b26cb9  fleet/migrations/0012_activeusersession.py
fe12eb1d706e680ebdf5e1af08fc071f961e8c994fb882345e0ca5c12d709ded  fleet/migrations/0013_inspectiontemplate_inspection_type_and_more.py
cf300e180165a5be3bd5ccd66b9377c2484d4a32b589197b09d49b00f43b44e6  fleet/migrations/0014_drivercertificate.py
b74cbb3aa8652bb0e2c40f5a4cb96b51ed7ef8d99487e71ea84abf319dc2e502  fleet/migrations/0015_vehiclecertificate.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  fleet/migrations/__init__.py
6bf6e6dddcb16c0473f75031e938687c16baff8bce505718160dc42c8b87dc53  fleet/models.py
8067230611e9736f89f1138e23159500674ff61dbdd5e241f8d27764f5023e43  fleet/report_engine.py
cab28987f16337a6f78d241acc91ad4f0327a981d01f27c3a619a8f213146b07  fleet/security.py
0f576f04e1e86995d06cacaf950d1829c3fe090f63a3abd47827dba75452310b  fleet/session_guard.py
45bc2c2595286d838722377c10868ac8c25bb06156e409291b9c0fbcab1f53c8  fleet/status_flow.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  fleet/templatetags/__init__.py
c2abc49b128331f3f2e3fc13ce1bcf3c9ba587ef0ac042f17b33d23ba88bf1c1  fleet/templatetags/status_tags.py
4c8891ae0d58a4ee1322002c76036719bf7ef4c64da58fd3510936567e0c164c  fleet/tenancy.py
a6f4f8a06839da07b621df70b7f3df2d8dbfa1dfbd861333a42ee5a75624f067  fleet/urls.py
65330fce8a54ddfe3482f163074be032215a1a21a969388ca15f6fcc64eefef3  fleet/validators.py
93f1f3a2a036b1c61952bac8181bfe2f87a078ab3fe42e1dcbeb0b6adba309c1  fleet/vehicle_certs.py
1020f6a3f1105d0ddb3a28748958c1b5bae12f6882e1f1c70439718c661fbda4  fleet/views.py
173d370df14df3458ab2e6ec03d82b2f70ae4c9b976d4533ca3949a6f785e97b  manage.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  release3/__init__.py
afed3507d6059878404d0cc2b82da529a7be34dab855e3f577b938f3c0d0afcc  release3/admin.py
1ef1a8a38860aceb31822f34a9032ec85dcabdf9f5382eca59eb94f1d4a8e318  release3/apps.py
2a9e4c3430e7396e0c3aedfbcff246b7521f81e5278010c50bd9b5690c9d8772  release3/forms.py
86a4a06d6a431821a25b7361b45b66b75488099053dc5f240b388285cf5498b0  release3/migrations/0001_initial.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  release3/migrations/__init__.py
75b8f77b041434603ddd4689bc48bfcc2e0f58381875e25f6ad999ae7a6b10f0  release3/models.py
e8a53382356afdea4e5f86113498fa4fb65d08be9597c36928c9fdf36a55f344  release3/static/release3/release3.css
f166d5bfe8afff59092f598b95f97684693edc6f7f7f242f54887f24583ae682  release3/templates/release3/dashboard.html
89463e534237fb1722ed8f1bd3632252a59e0a447e06d6387170762e2148efd4  release3/templates/release3/form.html
e15b4d95d423f6ddb12522296e4676ec875500910b1051ba84953fdf92edf168  release3/templates/release3/list.html
fdd5ec330131d041061c901fb74e3cc5d4100401fe8d20d2b9e9b0a347cc0dec  release3/urls.py
bc9140010135ad2f5608b6a3fb30710832912879c3b7a76cc6457bf2e07673aa  release3/views.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  release4/__init__.py
15618e1a9c4be7c3d96ce10023cb4779b9bc5ba71fb235be929beef5d74ee4f9  release4/admin.py
b0c1bcd5be53346184aaa17188e99bb48bb814b9a21a223d813a4d52445d0835  release4/apps.py
65ac953d69b3ee41f302409969ba387bca93b9175d35a961025ad33263613daa  release4/forms.py
ce2d27373e9d93aff188c55cf6f8645656b897250c8603eb43b39bfd868720f2  release4/migrations/0001_initial.py
01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b  release4/migrations/__init__.py
4cd1b8e24b08e56231e409332f70c6809793d1c7ee2407a6969fa6acad4f0c82  release4/models.py
bbc3a43b4d0eacd521bb9235e7c62f1dc259ffca9b5f455c00a1118624e99522  release4/static/release4/release4.css
79e0f3fa5e9964ebe6078841315f0a65415a29ec81e913945c54e37cde3e9d09  release4/templates/release4/dashboard.html
ea74fc20b43374940691691a743eb88749e02f95abcc3a1cedc75afb984ed46a  release4/templates/release4/form.html
837e950d2f19a2df24f104f50ea34f6418d1ad801f385f198820520ff6c4ef23  release4/templates/release4/list.html
71a1b595c5c0c916b8e97dddf9bd97bdfbf4bc520a5786578a09117941859fa6  release4/urls.py
0c6d2ac4b57570bef2334c487e939e181992b15aebd560813498512adfc70313  release4/views.py
56fa82ea7c6da2b612fb0f34d50338f4936d516dbf667fd3ce865df814904026  repair_all_organizations_login.sh
de339e732ca7af05c81dcae7ab5ced6f265a1b61477d05837391ff547bc3b911  requirements.txt
d9a2bc3b34065eb45569ebed8023a606c2a8c19ed0539da9fec7fd7d431efa3a  static/css/app.css
e4f9c8e92abd65c22a4ad61a58ce4fefc4605a2945701f404fb42f285df24aab  static/js/app.js
d6c61672aab020a024d5e752d4115c514e4270b66f9f5745793a6ecaab3ec43b  templates/admin/base_site.html
38ed1ca783e66db318ef2c546c9b96646044664289597d38d973a22cdbd333a2  templates/admin/index.html
dd39cde67ead326cd47ed98c7d1d27410ab6dea604405b2918bee66719519a4d  templates/base.html
e37b6deb47d939ff5cff4e5f4697fdbdc492ed190ce3af427be6507eea5773a2  templates/fleet/_audit_trail.html
76b65f7824bc563c24bfb2de0b7d1f2d7ccee4f14e6889e94e9231ab8ec3034f  templates/fleet/_status_timeline.html
1e13bb181629c43c544314bb64853c8cdf6d28aee4ca912ee89ae9f692d26682  templates/fleet/_status_tracker.html
2ff68c33b8ddf8d85b68db94f7d27b57f8a272c38f0d023627ef0b9fee011cb0  templates/fleet/batch_upload.html
d9e2606020e4e14c5bfc3d73fb8e6f388587ec4eedc563ba87e5eb9733994542  templates/fleet/confirm_delete.html
06bdcbec1febc88fb6fe4199efd865b679b7475f8cf45f7a2edcc4020d80cded  templates/fleet/dashboard.html
61aabcad1f207ae81df96518bfb9b4754af7036f4afc8012684985ec152cede0  templates/fleet/detail.html
6f7e140becd81d982ea721b141992c45ded004366cc41b2748616792a3dd4ee7  templates/fleet/driver_certificates.html
4be4ff26d3e53f051889afb019b109189fad82d835232a4edfcecd6a16a46ca9  templates/fleet/form.html
673c6e09fa792d59fcdfa63645ebb7212979d4ea5c9c773d666de1342bf0d1d7  templates/fleet/inspection_form.html
dc7b1f22174c0ff9e26a9e4a5dd8a76532114584988a8cff53d94d71a96b87a5  templates/fleet/journey_form.html
f753dcf387aae6c4ebaf810fe6228824508f6a86518df1bca86cea0e74b10ea4  templates/fleet/list.html
f574013ef86a4b2eb1619b76f60a77d499b72bf01b0996755811f79088d93640  templates/fleet/module_list.html
8c14da05fd0c4cb5beccf1476ba2c8e16ad37b1fe3be22ca2073f279700de88a  templates/fleet/reports.html
55a3c4e01ed7189f5b418312fe165577c7509c54b523dbac117202d3246460a4  templates/fleet/vehicle_certificates.html
380c7a49cd549c247a862292a03be05bed953045ee2acb64f5c43ae3a554bc9e  templates/registration/login.html

```

### `deploy_apexfleet.sh`
```sh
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

```

### `fix_theme_base.py`
```python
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

```

### `fix_theme_base_v2.py`
```python
#!/usr/bin/env python3
import os
import shutil
import subprocess
from datetime import datetime
from pathlib import Path

ROOT = Path("/var/www/myfleetapp")
BASE_HTML = ROOT / "templates/base.html"
STAMP = datetime.now().strftime("%Y%m%d_%H%M%S")

def main():
    if not BASE_HTML.exists():
        raise SystemExit(f"ERROR: {BASE_HTML} not found.")

    backup_dir = ROOT / "logs" / f"theme_fix_backup_{STAMP}"
    backup_dir.mkdir(parents=True, exist_ok=True)
    shutil.copy2(BASE_HTML, backup_dir / "base.html")
    print(f"Backed up templates/base.html -> {backup_dir / 'base.html'}")

    content = BASE_HTML.read_text(encoding="utf-8")

    style_start = content.find("<style>")
    style_end = content.find("</style>")
    if style_start == -1 or style_end == -1:
        raise SystemExit("ERROR: Could not locate <style> block in templates/base.html")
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

updated_content = content[:style_start] + clean_style + content[style_end:]
BASE_HTML.write_text(updated_content, encoding="utf-8")
print("Updated templates/base.html")

subprocess.run(["chown", "myfleetapp:apache", str(BASE_HTML)], check=True)
os.chmod(BASE_HTML, 0o664)
print("Set ownership (myfleetapp:apache) and permissions (664)")

subprocess.run(["systemctl", "restart", "httpd"], check=True)
print("Restarted httpd successfully!")

if Path(__file__).resolve().parent == ROOT:
    Path(__file__).unlink(missing_ok=True)
    print("Cleaned up temporary patch file.")

if __name__ == "__main__":
    main()

```

### `manage.py`
```python
#!/usr/bin/env python3
import os, sys
if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    from django.core.management import execute_from_command_line
    execute_from_command_line(sys.argv)

```

### `repair_all_organizations_login.sh`
```sh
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

```

### `requirements.txt`
```txt
Django>=5.2,<5.3
psycopg[c]==3.3.9
python-dotenv>=1.0,<2
whitenoise>=6.8,<7
gunicorn>=23,<24

```

### `config/__init__.py`
```python


```

### `config/apache_wsgi.py`
```python
import os
from pathlib import Path
from dotenv import load_dotenv
from django.core.wsgi import get_wsgi_application

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
application = get_wsgi_application()

```

### `config/settings.py`
```python
import os
from pathlib import Path
from django.core.exceptions import ImproperlyConfigured
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")


def env_bool(name, default=False):
    return os.environ.get(name, str(default)).strip().lower() in {"1", "true", "yes", "on"}


def env_list(name, default=""):
    return [value.strip() for value in os.environ.get(name, default).split(",") if value.strip()]


DEBUG = env_bool("DJANGO_DEBUG", False)
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "").strip()
if not SECRET_KEY:
    if DEBUG:
        SECRET_KEY = "development-only-key-do-not-use-in-production"
    else:
        raise ImproperlyConfigured("DJANGO_SECRET_KEY is required when DJANGO_DEBUG=False.")

ALLOWED_HOSTS = env_list(
    "DJANGO_ALLOWED_HOSTS",
    "myfleetapp.local,localhost,127.0.0.1,10.185.77.177",
)
CSRF_TRUSTED_ORIGINS = env_list(
    "DJANGO_CSRF_TRUSTED_ORIGINS",
    "http://myfleetapp.local:8020,http://127.0.0.1:8020,http://localhost:8020,http://10.185.77.177:8020",
)

INSTALLED_APPS = [
    "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
    "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles",
    "django.contrib.humanize", "fleet", "release3", "release4",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "whitenoise.middleware.WhiteNoiseMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "fleet.session_guard.SingleBrowserSessionMiddleware",
    "fleet.tenancy.TenantMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "fleet.security.SecurityHeadersMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [BASE_DIR / "templates"],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {"default": {
    "ENGINE": "django.db.backends.postgresql",
    "NAME": os.environ.get("DB_NAME", "myfleetapp"),
    "USER": os.environ.get("DB_USER", "myfleetapp_user"),
    "PASSWORD": os.environ.get("DB_PASSWORD", ""),
    "HOST": os.environ.get("DB_HOST", "127.0.0.1"),
    "PORT": os.environ.get("DB_PORT", "5432"),
    "CONN_MAX_AGE": int(os.environ.get("DB_CONN_MAX_AGE", "60")),
    "OPTIONS": {"connect_timeout": int(os.environ.get("DB_CONNECT_TIMEOUT", "5"))},
}}

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator", "OPTIONS": {"min_length": 12}},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "en-us"
TIME_ZONE = os.environ.get("TIME_ZONE", "Africa/Kampala")
USE_I18N = True
USE_TZ = True
USE_THOUSAND_SEPARATOR = True
THOUSAND_SEPARATOR = ","
DECIMAL_SEPARATOR = "."
NUMBER_GROUPING = 3

STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
STATICFILES_DIRS = [BASE_DIR / "static"]
STORAGES = {"staticfiles": {"BACKEND": "whitenoise.storage.CompressedManifestStaticFilesStorage"}}
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

LOGIN_URL = "login"
LOGIN_REDIRECT_URL = "/"
LOGOUT_REDIRECT_URL = "login"
ADMIN_URL = os.environ.get("DJANGO_ADMIN_URL", "admin/").strip().strip("/") + "/"

SECURE_CONTENT_TYPE_NOSNIFF = True
SECURE_REFERRER_POLICY = "same-origin"
X_FRAME_OPTIONS = "DENY"
SECURE_CROSS_ORIGIN_OPENER_POLICY = "same-origin"
SESSION_COOKIE_HTTPONLY = True
SESSION_COOKIE_SAMESITE = "Lax"
CSRF_COOKIE_HTTPONLY = True
CSRF_COOKIE_SAMESITE = "Lax"
SESSION_COOKIE_AGE = int(os.environ.get("SESSION_COOKIE_AGE", "28800"))
SESSION_EXPIRE_AT_BROWSER_CLOSE = True
SESSION_SAVE_EVERY_REQUEST = True

SECURE_COOKIES = env_bool("DJANGO_SECURE_COOKIES", False)
SESSION_COOKIE_SECURE = SECURE_COOKIES
CSRF_COOKIE_SECURE = SECURE_COOKIES
SECURE_SSL_REDIRECT = env_bool("DJANGO_SECURE_SSL_REDIRECT", False)
SECURE_HSTS_SECONDS = int(os.environ.get("DJANGO_HSTS_SECONDS", "0")) if SECURE_COOKIES else 0
SECURE_HSTS_INCLUDE_SUBDOMAINS = env_bool("DJANGO_HSTS_INCLUDE_SUBDOMAINS", False)
SECURE_HSTS_PRELOAD = False
if env_bool("DJANGO_BEHIND_HTTPS_PROXY", False):
    SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

FILE_UPLOAD_MAX_MEMORY_SIZE = 5 * 1024 * 1024
DATA_UPLOAD_MAX_MEMORY_SIZE = 10 * 1024 * 1024
DATA_UPLOAD_MAX_NUMBER_FIELDS = 2000
FILE_UPLOAD_PERMISSIONS = 0o640
FILE_UPLOAD_DIRECTORY_PERMISSIONS = 0o750

LOGIN_FAILURE_LIMIT = int(os.environ.get("LOGIN_FAILURE_LIMIT", "5"))
LOGIN_COOLOFF_SECONDS = int(os.environ.get("LOGIN_COOLOFF_SECONDS", "900"))

CACHES = {"default": {
    "BACKEND": "django.core.cache.backends.locmem.LocMemCache",
    "LOCATION": "apexfleet-security-cache",
    "TIMEOUT": 900,
}}

```

### `config/urls.py`
```python
from fleet.tenancy import TenantLoginView
from django.conf import settings
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path(settings.ADMIN_URL, admin.site.urls),
    path("accounts/login/", TenantLoginView.as_view(), name="login"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("procurement/", include("release3.urls")),
    path("workshop/", include("release4.urls")),
    path("", include("fleet.urls")),
]

```

### `config/wsgi.py`
```python
import os
from django.core.wsgi import get_wsgi_application
os.environ.setdefault("DJANGO_SETTINGS_MODULE","config.settings")
application=get_wsgi_application()

```

### `fleet/__init__.py`
```python


```

### `fleet/admin.py`
```python
from django.contrib import admin
from .models import (
    Organization, OrganizationMembership, Location, Department, VehicleType,
    Driver, Vehicle, Attachment, VehicleDocument, VehicleAssignment, MeterReading,
    InspectionTemplate, InspectionItem, Inspection, InspectionResult, Defect,
    MaintenancePlan, ServiceReminder, Vendor, WorkOrder, WorkOrderTask,
    WorkOrderLabour, WorkOrderCost, ApprovalRule, WorkOrderApproval, VehicleDowntime,
    FuelStation, FuelCard, FuelImportBatch, FuelTransaction, FuelException,
    InventoryItem, StockLocation, StockMovement, WorkOrderPart,
    Notification, AuditLog, BackupRun
)

admin.site.site_header = "ApexFleet"
admin.site.site_title = "ApexFleet System Admin"
admin.site.index_title = "Fleet Configuration & Master Data"
admin.site.enable_nav_sidebar = True


@admin.register(Organization)
class OrganizationAdmin(admin.ModelAdmin):
    list_display = ("name", "timezone", "created_at")
    search_fields = ("name", "timezone")



from django import forms as _admin_forms

MODULE_CHOICES = [
    ("vehicle", "Vehicles"),
    ("driver", "Drivers"),
    ("inspection", "Inspections (DVIR)"),
    ("defect", "Defects"),
    ("maintenance", "PM Plans"),
    ("workorder", "Work Orders"),
    ("customer", "Customers"),
    ("order", "Orders & Dispatch"),
    ("journey", "Journey Management"),
    ("fuel", "Fuel Logs"),
    ("item", "Parts Inventory"),
    ("movement", "Stock Ledger"),
    ("reports", "Analytics & Reports"),
]

class OrganizationMembershipAdminForm(_admin_forms.ModelForm):
    modules = _admin_forms.MultipleChoiceField(
        choices=MODULE_CHOICES,
        widget=_admin_forms.CheckboxSelectMultiple,
        required=False,
        label="Permitted Modules (leave all unchecked for Full Access)",
    )

    class Meta:
        model = OrganizationMembership
        fields = ["user", "organization", "role", "custom_role", "is_default", "modules"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            raw = (self.instance.allowed_modules or "").strip()
            if raw and raw != "all":
                self.fields["modules"].initial = [x.strip() for x in raw.split(",")]
            else:
                self.fields["modules"].initial = [k for k, _ in MODULE_CHOICES]

    def save(self, commit=True):
        inst = super().save(commit=False)
        selected = self.cleaned_data.get("modules") or []
        if not selected or len(selected) == len(MODULE_CHOICES):
            inst.allowed_modules = "all"
        else:
            inst.allowed_modules = ",".join(selected)
        if commit:
            inst.save()
        return inst

@admin.register(OrganizationMembership)
class OrganizationMembershipAdmin(admin.ModelAdmin):
    form = OrganizationMembershipAdminForm
    list_display = ("user", "organization", "role", "custom_role", "allowed_modules", "is_default")
    list_filter = ("organization", "role", "is_default")
    search_fields = ("user__username", "user__email", "organization__name")


@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ("code", "name", "organization", "created_at")
    list_filter = ("organization",)
    search_fields = ("code", "name", "organization__name")


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "created_at")
    list_filter = ("organization",)
    search_fields = ("name", "organization__name")


@admin.register(VehicleType)
class VehicleTypeAdmin(admin.ModelAdmin):
    list_display = ("name", "created_at")
    search_fields = ("name",)


@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ("employee_no", "full_name", "organization", "licence_no", "licence_expiry", "status")
    list_filter = ("organization", "status")
    search_fields = ("employee_no", "full_name", "licence_no")


@admin.register(Vehicle)
class VehicleAdmin(admin.ModelAdmin):
    list_display = ("registration_no", "vin", "make", "model", "model_year", "organization", "location", "status", "current_odometer_km")
    list_filter = ("organization", "status", "vehicle_type", "location")
    search_fields = ("registration_no", "vin", "make", "model")


@admin.register(InspectionTemplate)
class InspectionTemplateAdmin(admin.ModelAdmin):
    list_display = ("name", "vehicle_type", "version", "is_published")
    list_filter = ("vehicle_type", "is_published")
    search_fields = ("name",)


@admin.register(InspectionItem)
class InspectionItemAdmin(admin.ModelAdmin):
    list_display = ("display_order", "label", "template", "severity_on_fail", "is_required")
    list_filter = ("template", "severity_on_fail", "is_required")
    search_fields = ("label", "template__name")


@admin.register(Inspection)
class InspectionAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "driver", "inspection_type", "status", "performed_at")
    list_filter = ("inspection_type", "status", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "driver__full_name", "driver__employee_no")


@admin.register(Defect)
class DefectAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "severity", "status", "description", "reported_at")
    list_filter = ("severity", "status", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "description")


@admin.register(MaintenancePlan)
class MaintenancePlanAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "name", "interval_days", "interval_km", "last_service_date", "last_service_km")
    list_filter = ("vehicle__organization",)
    search_fields = ("vehicle__registration_no", "name")


@admin.register(ServiceReminder)
class ServiceReminderAdmin(admin.ModelAdmin):
    list_display = ("maintenance_plan", "status", "due_date", "due_km", "generated_at")
    list_filter = ("status",)
    search_fields = ("maintenance_plan__vehicle__registration_no", "maintenance_plan__name")


@admin.register(Vendor)
class VendorAdmin(admin.ModelAdmin):
    list_display = ("name", "organization", "status")
    list_filter = ("organization", "status")
    search_fields = ("name",)


@admin.register(WorkOrder)
class WorkOrderAdmin(admin.ModelAdmin):
    list_display = ("work_order_no", "vehicle", "organization", "origin_type", "status", "estimated_cost", "opened_at")
    list_filter = ("organization", "status", "origin_type")
    search_fields = ("work_order_no", "vehicle__registration_no", "description")


@admin.register(FuelStation)
class FuelStationAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "organization")
    list_filter = ("organization",)
    search_fields = ("name", "location")


@admin.register(FuelTransaction)
class FuelTransactionAdmin(admin.ModelAdmin):
    list_display = ("external_ref", "vehicle", "driver", "litres", "total_cost", "validation_status", "transaction_at")
    list_filter = ("organization", "validation_status", "fuel_type")
    search_fields = ("external_ref", "vehicle__registration_no", "driver__full_name")


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ("item_code", "description", "organization", "unit_of_measure", "reorder_level", "standard_cost")
    list_filter = ("organization",)
    search_fields = ("item_code", "description")


@admin.register(StockMovement)
class StockMovementAdmin(admin.ModelAdmin):
    list_display = ("item", "stock_location", "movement_type", "quantity", "unit_cost", "occurred_at")
    list_filter = ("movement_type", "stock_location")
    search_fields = ("item__item_code", "item__description", "note")


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("occurred_at", "organization", "actor_user", "entity_type", "action")
    list_filter = ("organization", "entity_type", "action")
    search_fields = ("entity_type", "action", "actor_user__username")


# Register remaining supporting models cleanly
for m in [
    Attachment, VehicleDocument, VehicleAssignment, MeterReading,
    InspectionResult, WorkOrderTask, WorkOrderLabour, WorkOrderCost,
    ApprovalRule, WorkOrderApproval, VehicleDowntime, FuelCard,
    FuelImportBatch, FuelException, StockLocation, WorkOrderPart,
    Notification, BackupRun
]:
    if not admin.site.is_registered(m):
        admin.site.register(m)

from .models import JourneyPlan
@admin.register(JourneyPlan)
class JourneyPlanAdmin(admin.ModelAdmin):
    list_display = ("journey_no", "vehicle", "driver", "origin", "destination", "risk_level", "status", "planned_departure")
    list_filter = ("organization", "status", "risk_level")
    search_fields = ("journey_no", "vehicle__registration_no", "driver__full_name", "origin", "destination")

from .models import Customer, TransportOrder

@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ("customer_code", "name", "contact_person", "phone", "organization", "status")
    list_filter = ("organization", "status")
    search_fields = ("customer_code", "name", "contact_person", "phone", "tax_id")

@admin.register(TransportOrder)
class TransportOrderAdmin(admin.ModelAdmin):
    list_display = ("order_no", "customer", "service_type", "pickup_location", "dropoff_location", "vehicle", "driver", "quoted_amount", "status")
    list_filter = ("organization", "status", "service_type")
    search_fields = ("order_no", "customer__name", "reference_po", "pickup_location", "dropoff_location", "vehicle__registration_no")

from .models import NavigationItem

@admin.register(NavigationItem)
class NavigationItemAdmin(admin.ModelAdmin):
    list_display = ("label", "module_key", "group", "display_order", "is_active", "global_visibility")
    list_editable = ("group", "display_order", "is_active")
    list_filter = ("group", "is_active")
    search_fields = ("label", "module_key", "url_path")
    ordering = ("group", "display_order", "label")
    list_per_page = 100

    @admin.display(description="Scope", ordering="is_active")
    def global_visibility(self, obj):
        return "All users" if obj.is_active else "Hidden"

    def has_add_permission(self, request):
        return request.user.is_superuser

    def has_change_permission(self, request, obj=None):
        return request.user.is_superuser

    def has_delete_permission(self, request, obj=None):
        return request.user.is_superuser


from .models import OrganizationRole

class OrganizationRoleAdminForm(_admin_forms.ModelForm):
    modules = _admin_forms.MultipleChoiceField(
        choices=MODULE_CHOICES,
        widget=_admin_forms.CheckboxSelectMultiple,
        required=False,
        label="Permitted Modules (leave all unchecked for Full Access)",
    )

    class Meta:
        model = OrganizationRole
        fields = ["organization", "name", "description", "modules", "can_create", "can_edit", "can_approve", "can_import_export"]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            raw = (self.instance.allowed_modules or "").strip()
            if raw and raw != "all":
                self.fields["modules"].initial = [x.strip() for x in raw.split(",")]
            else:
                self.fields["modules"].initial = [k for k, _ in MODULE_CHOICES]

    def save(self, commit=True):
        inst = super().save(commit=False)
        selected = self.cleaned_data.get("modules") or []
        if not selected or len(selected) == len(MODULE_CHOICES):
            inst.allowed_modules = "all"
        else:
            inst.allowed_modules = ",".join(selected)
        if commit:
            inst.save()
        return inst

@admin.register(OrganizationRole)
class OrganizationRoleAdmin(admin.ModelAdmin):
    form = OrganizationRoleAdminForm
    list_display = ("name", "organization", "allowed_modules", "can_create", "can_edit", "can_approve", "can_import_export")
    list_filter = ("organization", "can_create", "can_edit", "can_approve", "can_import_export")
    search_fields = ("name", "description", "organization__name")


from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

User = get_user_model()

class OrganizationMembershipInline(admin.TabularInline):
    model = OrganizationMembership
    extra = 1
    fields = ("organization", "role", "custom_role", "allowed_modules", "is_default")

if admin.site.is_registered(User):
    admin.site.unregister(User)

@admin.register(User)
class CustomUserAdmin(BaseUserAdmin):
    inlines = [OrganizationMembershipInline]

from .models import DriverCertificate
@admin.register(DriverCertificate)
class DriverCertificateAdmin(admin.ModelAdmin):
    list_display = ("driver", "certificate_type", "certificate_no", "issuing_authority", "expiry_date")
    list_filter = ("certificate_type", "driver__organization")
    search_fields = ("driver__full_name", "driver__employee_no", "certificate_no", "custom_title")

from .models import VehicleCertificate
@admin.register(VehicleCertificate)
class VehicleCertificateAdmin(admin.ModelAdmin):
    list_display = ("vehicle", "certificate_type", "certificate_no", "issuing_authority", "expiry_date")
    list_filter = ("certificate_type", "vehicle__organization")
    search_fields = ("vehicle__registration_no", "certificate_no", "custom_title")

```

### `fleet/apps.py`
```python
from django.apps import AppConfig
class FleetConfig(AppConfig):
    default_auto_field="django.db.models.BigAutoField"
    name="fleet"

    def ready(self):
        from . import session_guard  # noqa

```

### `fleet/audit.py`
```python
import uuid
from .models import AuditLog


def _serialize_instance(obj):
    data = {}
    for f in obj._meta.fields:
        if f.name in {"created_at", "updated_at"}:
            continue
        val = getattr(obj, f.name)
        data[f.name] = str(val) if val is not None else None
    return data


def _to_uuid_or_namespace(pk):
    try:
        return uuid.UUID(str(pk))
    except (ValueError, TypeError):
        return uuid.uuid5(uuid.NAMESPACE_DNS, f"apexfleet-{pk}")


def record_audit(request, obj, action, old_values=None, new_values=None):
    org = getattr(request, "org", None) or getattr(obj, "organization", None)
    if not org and hasattr(obj, "vehicle") and getattr(obj.vehicle, "organization_id", None):
        org = obj.vehicle.organization
    if not org and hasattr(obj, "driver") and getattr(obj.driver, "organization_id", None):
        org = obj.driver.organization
    if not org and hasattr(obj, "item") and getattr(obj.item, "organization_id", None):
        org = obj.item.organization
    if not org:
        return
    AuditLog.objects.create(
        organization=org,
        actor_user=request.user if getattr(request, "user", None) and request.user.is_authenticated else None,
        entity_type=obj.__class__.__name__,
        entity_id=_to_uuid_or_namespace(obj.pk),
        action=action,
        old_values=old_values or {},
        new_values=new_values if new_values is not None else _serialize_instance(obj),
    )

```

### `fleet/batch_import.py`
```python
import csv, io, re
from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.db import transaction
from django.utils import timezone
from .models import (
    Organization, Location, VehicleType, Vehicle, Driver,
    MeterReading, InventoryItem, FuelTransaction
)

IMPORTABLE_KINDS = {"vehicle", "driver", "fuel", "item"}

SAMPLE_HEADERS = {
    "vehicle": ["Registration number", "Asset description", "Asset type", "Site", "Odometer", "Status"],
    "driver": ["Name", "Driver ID", "Employee number", "Mobile number", "Site"],
    "item": ["item_code", "description", "unit_of_measure", "reorder_level", "standard_cost"],
    "fuel": ["external_ref", "registration_no", "transaction_at", "fuel_type", "litres", "unit_price"],
}

SAMPLE_ROWS = {
    "vehicle": [["UA 258CG", "Kayoola Diesel Coach", "Heavy Passenger Vehicle - Bus - Single Decker", "Kira Motors", "22177", "Available"]],
    "driver": [["Abas MANDU", "417", "12974742 - C,CE,D1,D", "+256775552661", "TILENGA Site Fleet_CFAO_TANGI"]],
    "item": [["FLT-OIL-01", "15W40 Engine Oil", "Litres", "50", "18000"]],
    "fuel": [["FUEL-001", "UA 258CG", "2026-11-17 08:30", "Diesel", "120.5", "5150"]],
}

SKIP_DRIVER_PREFIXES = (
    "automatically created driver", "emergency tag", "unknown",
    "unmatched extended driverid", "installer", "reserve "
)


def _get_val(row, *candidates):
    norm_map = {" ".join(k.split()).lower(): (v or "").strip() for k, v in row.items() if k}
    for c in candidates:
        if c.lower() in norm_map:
            return norm_map[c.lower()]
    return ""


def _parse_make_model(desc, reg_no):
    clean = desc.strip()
    if reg_no:
        reg_compact = reg_no.replace(" ", "")
        tokens = clean.split()
        if tokens and tokens[0].replace(" ", "").upper() == reg_compact.upper():
            clean = " ".join(tokens[1:]).strip()
        elif len(tokens) >= 2 and (tokens[0] + tokens[1]).upper() == reg_compact.upper():
            clean = " ".join(tokens[2:]).strip()
    parts = clean.split(None, 1)
    if len(parts) == 2:
        return parts[0][:80], parts[1][:80]
    if len(parts) == 1:
        return parts[0][:80], "Standard"
    return "Fleet", "Vehicle"


def _parse_permit(raw_emp, fallback_id):
    s = raw_emp.strip()
    if not s or "@" in s:
        return f"LIC-{fallback_id}", ""
    # Handle formats like "12974742 - C,CE,D1,D" or "14242319/C1,C,D1,D" or "C, CE, D1, D"
    m = re.match(r"^([A-Za-z0-9]{5,20})\s*[-/,\s]\s*(.+)$", s)
    if m:
        return m.group(1)[:60], m.group(2).strip()[:80]
    if re.match(r"^[A-Za-z0-9]{5,20}$", s):
        return s[:60], ""
    return f"LIC-{fallback_id}", s[:80]


@transaction.atomic
def process_csv_upload(kind, file_obj, user, org=None):
    if org is None:
        raise ValueError("Select an active organization before importing records.")

    raw = file_obj.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))
    count = 0

    if kind == "vehicle":
        default_loc, _ = Location.objects.get_or_create(organization=org, code="MAIN", defaults={"name": "Main Depot"})
        for row in reader:
            reg = " ".join(_get_val(row, "Registration number", "registration_no").split()).upper()
            desc = _get_val(row, "Asset description", "description")
            asset_type = _get_val(row, "Asset type", "vehicle_type")
            site = _get_val(row, "Site", "location")
            odo_raw = _get_val(row, "Odometer", "current_odometer_km")
            status_raw = _get_val(row, "Status", "status")

            if not reg:
                continue

            vtype = None
            if asset_type:
                vtype, _ = VehicleType.objects.get_or_create(name=asset_type[:80])

            loc = default_loc
            if site:
                loc, _ = Location.objects.get_or_create(
                    organization=org,
                    code=site[:30].upper(),
                    defaults={"name": site[:120]},
                )

            make, model_name = _parse_make_model(desc, reg)
            status = "Active" if status_raw.lower() in {"", "available", "active"} else (
                status_raw if status_raw in {"Active", "Unsafe", "Maintenance", "Disposed"} else "Active"
            )

            odo_val = None
            if odo_raw:
                try:
                    odo_val = Decimal(odo_raw.replace(",", ""))
                except InvalidOperation:
                    odo_val = None

            vehicle, _ = Vehicle.objects.update_or_create(
                organization=org,
                registration_no=reg,
                defaults={
                    "vehicle_type": vtype,
                    "location": loc,
                    "make": make,
                    "model": model_name,
                    "status": status,
                    **({"current_odometer_km": odo_val} if odo_val is not None else {}),
                },
            )
            if odo_val is not None:
                MeterReading.objects.create(
                    vehicle=vehicle, reading_type="Odometer", reading=odo_val,
                    source_type="CSVImport", is_confirmed=True
                )
            count += 1

    elif kind == "driver":
        default_expiry = timezone.localdate() + timezone.timedelta(days=365)
        for idx, row in enumerate(reader, start=2):
            name = " ".join(_get_val(row, "Name", "full_name").split())
            drv_id = _get_val(row, "Driver ID", "employee_no")
            emp_raw = _get_val(row, "Employee number", "licence_no")
            site = _get_val(row, "Site", "status")

            if not name or name.lower().startswith(SKIP_DRIVER_PREFIXES):
                continue

            emp_no = (drv_id or f"DRV-{idx}")[:40]
            lic_no, lic_classes = _parse_permit(emp_raw, f"{org.pk.hex[:6]}-{emp_no}")
            status = "Inactive" if "decommissioned" in site.lower() else "Active"

            # Ensure licence_no stays unique across DB
            existing_lic = Driver.objects.filter(licence_no=lic_no).exclude(organization=org, employee_no=emp_no).first()
            if existing_lic:
                lic_no = f"{lic_no}-{emp_no}"[:60]

            Driver.objects.update_or_create(
                organization=org,
                employee_no=emp_no,
                defaults={
                    "full_name": name[:150],
                    "status": status,
                    "licence_no": lic_no,
                    "licence_classes": lic_classes,
                    "licence_expiry": default_expiry,
                },
            )
            count += 1

    elif kind == "item":
        for row in reader:
            code = _get_val(row, "item_code").upper()
            desc = _get_val(row, "description")
            if not code or not desc:
                continue
            InventoryItem.objects.update_or_create(
                organization=org,
                item_code=code[:40],
                defaults={
                    "description": desc[:200],
                    "unit_of_measure": _get_val(row, "unit_of_measure") or "Unit",
                    "reorder_level": Decimal(_get_val(row, "reorder_level") or "0"),
                    "standard_cost": Decimal(_get_val(row, "standard_cost") or "0"),
                },
            )
            count += 1

    elif kind == "fuel":
        for row in reader:
            reg = " ".join(_get_val(row, "registration_no", "Registration number").split()).upper()
            vehicle = Vehicle.objects.filter(organization=org, registration_no=reg).first()
            if not vehicle:
                continue
            litres = Decimal(_get_val(row, "litres") or "0")
            unit_price = Decimal(_get_val(row, "unit_price") or "0")
            FuelTransaction.objects.create(
                organization=org,
                external_ref=_get_val(row, "external_ref") or f"CSV-{timezone.now().timestamp()}",
                vehicle=vehicle,
                transaction_at=timezone.now(),
                fuel_type=_get_val(row, "fuel_type") or "Diesel",
                litres=litres,
                unit_price=unit_price,
                total_cost=litres * unit_price,
                validation_status="Confirmed",
            )
            count += 1

    return count

```

### `fleet/driver_certs.py`
```python
from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Driver, DriverCertificate
from .audit import record_audit


@login_required
def driver_certificates(request, pk):
    if not (request.user.is_superuser or request.user.is_staff or "driver" in getattr(request, "allowed_modules", set())):
        raise PermissionDenied("You do not have permission to manage driver certificates.")

    org = getattr(request, "org", None)
    qs = Driver.objects.filter(organization=org) if org else Driver.objects.all()
    driver = get_object_or_404(qs, pk=pk)

    if request.method == "POST":
        if getattr(request, "is_all_orgs", False) or org is None:
            messages.error(request, "All Organizations is read-only. Select one organization first.")
            return redirect("module_detail", kind="driver", pk=driver.pk)
        perms = getattr(request, "perms", {})
        if not (request.user.is_superuser or request.user.is_staff or perms.get("can_create") or perms.get("can_edit")):
            raise PermissionDenied("Your role does not allow adding driver certificates.")

        cert_type = (request.POST.get("certificate_type") or "DrivingLicence").strip()
        custom_title = (request.POST.get("custom_title") or "").strip()
        cert_no = (request.POST.get("certificate_no") or "").strip()
        issuer = (request.POST.get("issuing_authority") or "").strip()
        issued_raw = (request.POST.get("issued_date") or "").strip()
        expiry_raw = (request.POST.get("expiry_date") or "").strip()
        try:
            issued_date = date.fromisoformat(issued_raw) if issued_raw else None
            expiry_date = date.fromisoformat(expiry_raw) if expiry_raw else None
        except ValueError:
            issued_date = None
            expiry_date = None
        notes = (request.POST.get("notes") or "").strip()
        doc_file = request.FILES.get("document_file")

        if not cert_no or not expiry_date:
            messages.error(request, "Certificate Number and Expiry Date are required.")
        else:
            cert = DriverCertificate.objects.create(
                driver=driver,
                certificate_type=cert_type,
                custom_title=custom_title[:120],
                certificate_no=cert_no[:80],
                issuing_authority=issuer[:120],
                issued_date=issued_date,
                expiry_date=expiry_date,
                document_file=doc_file,
                notes=notes[:250],
            )
            record_audit(request, cert, "CREATE", {}, {"driver": str(driver), "certificate": str(cert)})
            messages.success(request, f"Added {cert.get_certificate_type_display()} for {driver.full_name}.")
            return redirect("driver_certificates", pk=driver.pk)

    today = timezone.localdate()
    soon_cutoff = today + timezone.timedelta(days=30)
    certs = list(driver.certificates.all())

    return render(request, "fleet/driver_certificates.html", {
        "title": f"Driver Certificates — {driver.full_name}",
        "driver": driver,
        "certs": certs,
        "cert_types": DriverCertificate.CERT_TYPES,
        "today": today,
        "soon_cutoff": soon_cutoff,
    })

```

### `fleet/forms.py`
```python
from django import forms
from .models import *
class StyledModelForm(forms.ModelForm):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        for f in self.fields.values(): f.widget.attrs.setdefault("class","form-control")
class VehicleForm(StyledModelForm):
    class Meta: model=Vehicle; exclude=["created_at","updated_at"]
class DriverForm(StyledModelForm):
    class Meta: model=Driver; exclude=["created_at","updated_at"]; widgets={"licence_expiry":forms.DateInput(attrs={"type":"date"})}
class WorkOrderForm(StyledModelForm):
    class Meta:
        model = WorkOrder
        exclude = ["work_order_no","created_at","updated_at","completed_at","verified_at","requested_by"]
        labels = {"assigned_user": "Assigned Mechanic(s)"}
        help_texts = {"assigned_user": "Select an active technician or mechanic registered for this organization."}

    def __init__(self, *args, organization=None, **kwargs):
        super().__init__(*args, **kwargs)
        org = organization or getattr(self.instance, "organization", None)
        field = self.fields.get("assigned_user")
        if field is not None:
            # WorkOrder retains its existing user FK for compatibility. Choices are
            # restricted to active Release 4 Technician records for the selected tenant.
            from django.contrib.auth import get_user_model
            from release4.models import TechnicianProfile
            User = get_user_model()
            technician_fields = {f.name for f in TechnicianProfile._meta.fields}
            tech_qs = TechnicianProfile.objects.all()
            if org is not None:
                if "organization" in technician_fields:
                    tech_qs = tech_qs.filter(organization=org)
                elif "workshop" in technician_fields:
                    tech_qs = tech_qs.filter(workshop__organization=org)
            if "active" in technician_fields:
                tech_qs = tech_qs.filter(active=True)
            elif "is_active" in technician_fields:
                tech_qs = tech_qs.filter(is_active=True)
            user_field = "user" if "user" in technician_fields else None
            if not user_field:
                field.queryset = User.objects.none()
                field.help_text = "Technician records must be linked to user accounts before assignment."
            else:
                user_ids = tech_qs.exclude(**{f"{user_field}__isnull": True}).values_list(f"{user_field}_id", flat=True)
                field.queryset = User.objects.filter(pk__in=user_ids, is_active=True).order_by("first_name", "last_name", "username")
                field.empty_label = "Select mechanic / technician"

    def clean(self):
        data=super().clean()
        if self.instance.pk and not self.instance.editable:
            raise forms.ValidationError("Closed work orders cannot be edited.")
        return data
class InspectionForm(StyledModelForm):
    class Meta: model=Inspection; exclude=["created_at","updated_at"]; widgets={"performed_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class DefectForm(StyledModelForm):
    class Meta: model=Defect; exclude=["created_at","updated_at","reported_at"]
class MaintenancePlanForm(StyledModelForm):
    class Meta: model=MaintenancePlan; exclude=["created_at","updated_at"]
class FuelTransactionForm(StyledModelForm):
    class Meta: model=FuelTransaction; exclude=["created_at","updated_at","import_batch"]; widgets={"transaction_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class InventoryItemForm(StyledModelForm):
    class Meta: model=InventoryItem; exclude=["created_at","updated_at"]
class StockMovementForm(StyledModelForm):
    class Meta: model=StockMovement; exclude=["created_at","updated_at"]; widgets={"occurred_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}

from .models import JourneyPlan
class JourneyPlanForm(forms.ModelForm):
    class Meta:
        model = JourneyPlan
        exclude = ['organization', 'journey_no']


from .models import Customer, TransportOrder

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = [
            "customer_code", "name", "status",
            "contact_person", "phone", "email",
            "tax_id", "payment_terms", "address",
        ]
        widgets = {
            "customer_code": forms.TextInput(attrs={"placeholder": "e.g. CUST-001"}),
            "name": forms.TextInput(attrs={"placeholder": "e.g. TotalEnergies EP Uganda"}),
            "contact_person": forms.TextInput(attrs={"placeholder": "Logistics Coordinator Name"}),
            "phone": forms.TextInput(attrs={"placeholder": "+256772000000"}),
            "email": forms.EmailInput(attrs={"placeholder": "logistics@client.co.ug"}),
            "tax_id": forms.TextInput(attrs={"placeholder": "URA TIN Number"}),
            "payment_terms": forms.TextInput(attrs={"placeholder": "Net 30 Days"}),
            "address": forms.TextInput(attrs={"placeholder": "Plot / Street, Kampala"}),
        }


class TransportOrderForm(forms.ModelForm):
    class Meta:
        model = TransportOrder
        fields = [
            "customer", "service_type", "status",
            "reference_po", "pickup_location", "dropoff_location",
            "scheduled_pickup", "scheduled_delivery",
            "vehicle", "driver", "journey_plan",
            "weight_tonnes", "currency", "quoted_amount",
            "cargo_details", "notes",
        ]
        widgets = {
            "reference_po": forms.TextInput(attrs={"placeholder": "Client LPO / Call-off No."}),
            "pickup_location": forms.TextInput(attrs={"placeholder": "e.g. Kampala Industrial Area"}),
            "dropoff_location": forms.TextInput(attrs={"placeholder": "e.g. Tilenga CPF - Buliisa"}),
            "scheduled_pickup": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "scheduled_delivery": forms.DateTimeInput(attrs={"type": "datetime-local"}, format="%Y-%m-%dT%H:%M"),
            "weight_tonnes": forms.NumberInput(attrs={"step": "0.01", "placeholder": "e.g. 12.50"}),
            "currency": forms.TextInput(attrs={"placeholder": "UGX"}),
            "quoted_amount": forms.NumberInput(attrs={"step": "0.01", "placeholder": "0.00"}),
            "cargo_details": forms.Textarea(attrs={"rows": 2, "placeholder": "Describe cargo, equipment, or passenger manifest..."}),
            "notes": forms.Textarea(attrs={"rows": 2, "placeholder": "Special handling or gate pass instructions..."}),
        }


from decimal import Decimal as _Dec
from django import forms as _f

_orig_modelform_init = _f.ModelForm.__init__
def _patched_modelform_init(self, *args, **kwargs):
    _orig_modelform_init(self, *args, **kwargs)
    for name, field in self.fields.items():
        if isinstance(field, _f.DecimalField):
            field.decimal_places = 1
            field.widget.attrs.setdefault("step", "0.1")
            val = self.initial.get(name)
            if isinstance(val, _Dec):
                self.initial[name] = f"{val:.1f}"

_f.ModelForm.__init__ = _patched_modelform_init

from django.core.exceptions import ValidationError as _ValErr
from django.utils import timezone as _tz

LOCKED_ON_EDIT = {
    "Vehicle": ["registration_no", "vin"],
    "Driver": ["employee_no", "licence_no"],
    "Customer": ["customer_code"],
    "InventoryItem": ["item_code"],
    "FuelTransaction": ["external_ref", "vehicle"],
    "StockMovement": ["item", "movement_type", "quantity"],
    "TransportOrder": ["customer"],
    "WorkOrder": ["vehicle", "origin_type"],
}

_prev_init = _f.ModelForm.__init__
def _strict_modelform_init(self, *args, **kwargs):
    _prev_init(self, *args, **kwargs)
    model_name = self._meta.model.__name__
    if getattr(self.instance, "pk", None) and not getattr(self.instance._state, "adding", True):
        for fname in LOCKED_ON_EDIT.get(model_name, []):
            if fname in self.fields:
                self.fields[fname].disabled = True
                self.fields[fname].help_text = "Locked after creation for audit integrity."

_f.ModelForm.__init__ = _strict_modelform_init

# Enforce cross-field validation on Vehicle, Driver, and TransportOrder
def _clean_vehicle_form(self):
    cleaned = super(VehicleForm, self).clean()
    reg = (cleaned.get("registration_no") or "").strip().upper()
    vin = (cleaned.get("vin") or "").strip().upper()
    if reg:
        cleaned["registration_no"] = " ".join(reg.split())
    if vin:
        cleaned["vin"] = vin
    if not cleaned.get("registration_no") and not cleaned.get("vin"):
        raise _ValErr("You must enter either a Registration Number or a Chassis VIN.")
    odo = cleaned.get("current_odometer_km")
    if getattr(self.instance, "pk", None) and odo is not None and self.instance.current_odometer_km is not None:
        if odo < self.instance.current_odometer_km:
            raise _ValErr(f"Odometer ({odo:,.1f} km) cannot be lower than the previous reading ({self.instance.current_odometer_km:,.1f} km).")
    return cleaned

def _clean_driver_form(self):
    cleaned = super(DriverForm, self).clean()
    exp = cleaned.get("licence_expiry")
    if exp and not getattr(self.instance, "pk", None) and exp < _tz.localdate():
        raise _ValErr("Cannot register a new driver with an already expired driving permit.")
    return cleaned

def _clean_order_form(self):
    cleaned = super(TransportOrderForm, self).clean()
    p_up = cleaned.get("scheduled_pickup")
    d_off = cleaned.get("scheduled_delivery")
    if p_up and d_off and d_off < p_up:
        raise _ValErr("Scheduled delivery time cannot be earlier than scheduled pickup time.")
    return cleaned

VehicleForm.clean = _clean_vehicle_form
DriverForm.clean = _clean_driver_form
TransportOrderForm.clean = _clean_order_form


_prev_strict_init = _f.ModelForm.__init__
def _no_draft_rollback_init(self, *args, **kwargs):
    _prev_strict_init(self, *args, **kwargs)
    inst = getattr(self, "instance", None)
    if getattr(inst, "pk", None) and not getattr(inst._state, "adding", True) and "status" in self.fields:
        cur_status = getattr(inst, "status", "")
        if cur_status and cur_status != "Draft":
            self.fields["status"].choices = [
                (val, lbl) for val, lbl in self.fields["status"].choices if val != "Draft"
            ]

_f.ModelForm.__init__ = _no_draft_rollback_init

class TenantMechanicWorkOrderForm(WorkOrderForm):
    assigned_mechanics=forms.ModelMultipleChoiceField(
        queryset=None, required=False, label="Assigned Mechanic(s)",
        help_text="Select one or more active technicians registered for the selected organization.",
        widget=forms.SelectMultiple(attrs={"size":"6"}),
    )
    class Meta(WorkOrderForm.Meta):
        labels={**getattr(WorkOrderForm.Meta,"labels",{}),"assigned_user":"Legacy assigned user"}
    def __init__(self,*args,organization=None,**kwargs):
        super().__init__(*args,**kwargs)
        from release4.models import TechnicianProfile,WorkOrderTechnicianAssignment
        org=organization or getattr(self.instance,"organization",None)
        qs=TechnicianProfile.objects.filter(active=True,user__is_active=True).select_related("user")
        self.fields["assigned_mechanics"].queryset=qs.filter(organization=org) if org else qs.none()
        if self.instance and self.instance.pk:
            self.fields["assigned_mechanics"].initial=WorkOrderTechnicianAssignment.objects.filter(work_order=self.instance,active=True).values_list("technician_id",flat=True)
        self.fields.pop("assigned_user",None)

# Replace the CONFIG-imported symbol without changing other forms.
WorkOrderForm=TenantMechanicWorkOrderForm

```

### `fleet/inspection_import.py`
```python
import csv, io
from datetime import datetime
from decimal import Decimal, InvalidOperation
from django.db import transaction
from django.utils import timezone
from .models import (
    Organization, Location, VehicleType, Vehicle, Driver,
    MeterReading, InspectionTemplate, Inspection, InspectionResult, Defect
)

COLUMN_TO_ORDER = [
    ("Is your driving permit still Valid?", 1),
    ("Vehicle has ABS", 2),
    ("Vehicle has Airbags for driver and front passenger", 3),
    ("Vehicle has 3-point seat belt for all passengers and driver", 4),
    ("Vehicle has Head Rests", 5),
    ("Vehicle has IVMS", 6),
    ("two warning triangles", 7),
    ("self-start", 8),
    ("beyond the 4 year validity period", 9),
    ("missing wheel nuts and caps", 10),
    ("body appearance", 11),
    ("interior still in good condition", 12),
    ("hazard lights, head lights", 13),
    ("jump cables, shackles", 14),
]

def _find_col(row, snippet):
    for k, v in row.items():
        if k and snippet.lower() in " ".join(k.split()).lower():
            return (v or "").strip()
    return ""

@transaction.atomic
def import_inspection_csv(file_obj, org):
    raw = file_obj.read().decode("utf-8-sig")
    reader = csv.DictReader(io.StringIO(raw))

    if not org:
        raise ValueError("No active organization selected.")
    vtype, _ = VehicleType.objects.get_or_create(name="Light Vehicle / Pickup")
    tpl = InspectionTemplate.objects.filter(is_published=True).order_by("-version").first()
    if not tpl:
        raise ValueError("No published InspectionTemplate found. Seed the checklist first.")

    items_by_order = {i.display_order: i for i in tpl.items.all()}
    imported = 0

    for idx, row in enumerate(reader, start=2):
        reg_no = _find_col(row, "Registration Number").upper()
        driver_name = _find_col(row, "Drivers' Name") or _find_col(row, "Driver")
        site_name = _find_col(row, "Operational site") or "Main Depot"
        odo_raw = _find_col(row, "Current Odometer")
        general_comment = _find_col(row, "General Comment")

        if not reg_no or not driver_name:
            continue

        loc, _ = Location.objects.get_or_create(
            organization=org,
            code=site_name[:30].upper(),
            defaults={"name": site_name},
        )
        vehicle, _ = Vehicle.objects.get_or_create(
            organization=org,
            registration_no=reg_no,
            defaults={"vehicle_type": vtype, "location": loc, "make": "Fleet", "model": "Asset"},
        )

        emp_code = f"DRV-{abs(hash(driver_name.lower())) % 100000:05d}"
        driver, _ = Driver.objects.get_or_create(
            organization=org,
            full_name=driver_name,
            defaults={
                "employee_no": emp_code,
                "licence_no": f"LIC-{emp_code}",
                "licence_expiry": timezone.localdate() + timezone.timedelta(days=365),
            },
        )

        meter = None
        if odo_raw:
            try:
                odo_val = Decimal(odo_raw.replace(",", ""))
                meter = MeterReading.objects.create(
                    vehicle=vehicle, reading_type="Odometer", reading=odo_val,
                    source_type="Inspection", is_confirmed=True
                )
                if not vehicle.current_odometer_km or odo_val > vehicle.current_odometer_km:
                    vehicle.current_odometer_km = odo_val
                    vehicle.save(update_fields=["current_odometer_km", "updated_at"])
            except InvalidOperation:
                pass

        insp = Inspection.objects.create(
            vehicle=vehicle,
            template=tpl,
            driver=driver,
            inspection_type="PreTrip",
            status="Submitted",
            meter_reading=meter,
        )

        for snippet, order in COLUMN_TO_ORDER:
            item = items_by_order.get(order)
            if not item:
                continue
            val = _find_col(row, snippet)
            norm = val.lower()
            if norm in {"yes", "y", "ok", "pass", "true", "1"}:
                res, comment = "Pass", ""
            elif norm in {"na", "n/a", ""}:
                res, comment = "NA", ""
            else:
                res = "Fail"
                comment = f"{val}" + (f" ({general_comment})" if general_comment else "")

            ir = InspectionResult.objects.create(
                inspection=insp, item=item, result=res, comment=comment
            )
            if res == "Fail":
                Defect.objects.create(
                    vehicle=vehicle,
                    inspection_result=ir,
                    severity=item.severity_on_fail,
                    description=f"[{item.label}] {comment}",
                )

        imported += 1
    return imported

```

### `fleet/middleware.py`
```python
from django.shortcuts import redirect
from .models import Organization, UserProfile

class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.tenant = None
        if request.user.is_authenticated:
            # Allow superusers to switch active tenant from the top bar
            switch_id = request.GET.get("switch_org")
            if switch_id and request.user.is_superuser:
                org = Organization.objects.filter(pk=switch_id).first()
                if org:
                    request.session["active_org_id"] = str(org.pk)
                    return redirect(request.path)

            active_id = request.session.get("active_org_id")
            if active_id and request.user.is_superuser:
                request.tenant = Organization.objects.filter(pk=active_id).first()

            if not request.tenant:
                profile = getattr(request.user, "profile", None)
                if not profile:
                    default_org, _ = Organization.objects.get_or_create(name="ApexFleet")
                    profile = UserProfile.objects.create(user=request.user, organization=default_org)
                request.tenant = profile.organization

        return self.get_response(request)

```

### `fleet/models.py`
```python
import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models, transaction
from django.db.models import Sum
from django.utils import timezone

class TimeStamped(models.Model):
    created_at=models.DateTimeField(auto_now_add=True); updated_at=models.DateTimeField(auto_now=True)
    class Meta: abstract=True
class Organization(TimeStamped):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); name=models.CharField(max_length=150,unique=True); timezone=models.CharField(max_length=50,default="Africa/Kampala")
    def __str__(self): return self.name
class Location(TimeStamped):
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="locations"); code=models.CharField(max_length=30); name=models.CharField(max_length=120)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","code"],name="uq_location_org_code")]
    def __str__(self): return f"{self.code} - {self.name}"
class Department(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=100)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","name"],name="uq_department_org_name")]
    def __str__(self): return self.name
class VehicleType(TimeStamped):
    name=models.CharField(max_length=80,unique=True)
    def __str__(self): return self.name
class Driver(TimeStamped):
    STATUS=[("Active","Active"),("Suspended","Suspended"),("Inactive","Inactive")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); employee_no=models.CharField(max_length=40); full_name=models.CharField(max_length=150); status=models.CharField(max_length=20,choices=STATUS,default="Active"); licence_no=models.CharField(max_length=60,unique=True); licence_classes=models.CharField(max_length=80,blank=True); licence_expiry=models.DateField()
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","employee_no"],name="uq_driver_org_employee")]
    def __str__(self): return f"{self.employee_no} - {self.full_name}"
class Vehicle(TimeStamped):
    STATUS=[("Active","Active"),("Unsafe","Unsafe"),("Maintenance","Maintenance"),("Disposed","Disposed")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); vehicle_type=models.ForeignKey(VehicleType,on_delete=models.PROTECT,null=True,blank=True); location=models.ForeignKey(Location,on_delete=models.PROTECT); department=models.ForeignKey(Department,on_delete=models.PROTECT,null=True,blank=True); registration_no=models.CharField(max_length=40,blank=True,null=True); vin=models.CharField(max_length=40,blank=True,null=True); make=models.CharField(max_length=80); model=models.CharField(max_length=80); model_year=models.PositiveSmallIntegerField(blank=True,null=True); status=models.CharField(max_length=30,choices=STATUS,default="Active"); current_odometer_km=models.DecimalField(max_digits=12,decimal_places=1,blank=True,null=True,validators=[MinValueValidator(0)]); current_engine_hours=models.DecimalField(max_digits=12,decimal_places=1,blank=True,null=True,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","registration_no"],condition=models.Q(registration_no__isnull=False),name="uq_vehicle_org_reg"),models.UniqueConstraint(fields=["organization","vin"],condition=models.Q(vin__isnull=False),name="uq_vehicle_org_vin")]
    def clean(self):
        if not self.registration_no and not self.vin: raise ValidationError("Enter a registration number or VIN.")
    def __str__(self): return self.registration_no or self.vin or str(self.id)
class Attachment(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); file=models.FileField(upload_to="attachments/%Y/%m/"); file_name=models.CharField(max_length=255); content_type=models.CharField(max_length=100); size_bytes=models.PositiveBigIntegerField(); uploaded_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT)
class VehicleDocument(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="documents"); document_type=models.CharField(max_length=40); expiry_date=models.DateField(null=True,blank=True); attachment=models.ForeignKey(Attachment,on_delete=models.PROTECT)
class VehicleAssignment(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="assignments"); driver=models.ForeignKey(Driver,on_delete=models.PROTECT); start_at=models.DateTimeField(); end_at=models.DateTimeField(null=True,blank=True)
    def clean(self):
        if self.end_at and self.end_at < self.start_at: raise ValidationError("End time cannot precede start time.")
        if VehicleAssignment.objects.exclude(pk=self.pk).filter(vehicle=self.vehicle,end_at__isnull=True).exists() and not self.end_at: raise ValidationError("Vehicle already has an active assignment.")
class MeterReading(TimeStamped):
    TYPES=[("Odometer","Odometer"),("EngineHours","Engine hours")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="meter_readings"); reading_type=models.CharField(max_length=20,choices=TYPES); reading=models.DecimalField(max_digits=12,decimal_places=1,validators=[MinValueValidator(0)]); recorded_at=models.DateTimeField(default=timezone.now); source_type=models.CharField(max_length=30,default="Manual"); source_id=models.UUIDField(null=True,blank=True); is_confirmed=models.BooleanField(default=False)

class InspectionTemplate(TimeStamped):
    TYPES=[("PreTrip","Pre-Trip"),("PreMobilisation","Pre-Mobilisation"),("Technical","Technical Checklist")];
    inspection_type=models.CharField(max_length=25,choices=TYPES,default="PreTrip");
    vehicle_type=models.ForeignKey(VehicleType,on_delete=models.PROTECT); name=models.CharField(max_length=120); version=models.PositiveIntegerField(default=1); is_published=models.BooleanField(default=False)
    class Meta: constraints=[models.UniqueConstraint(fields=["vehicle_type","name","version"],name="uq_inspection_template_version")]
    def __str__(self): return f"{self.name} v{self.version}"
class InspectionItem(TimeStamped):
    SEVERITY=[("Minor","Minor"),("Major","Major"),("Critical","Critical")]
    template=models.ForeignKey(InspectionTemplate,on_delete=models.PROTECT,related_name="items"); label=models.CharField(max_length=200); severity_on_fail=models.CharField(max_length=20,choices=SEVERITY); is_required=models.BooleanField(default=True); display_order=models.PositiveIntegerField()
    class Meta: ordering=["display_order"]
class Inspection(TimeStamped):
    TYPES=[("PreTrip","Pre-Trip"),("PreMobilisation","Pre-Mobilisation"),("Technical","Technical Checklist")]; STATUS=[("Draft","Draft"),("Submitted","Submitted"),("Reviewed","Reviewed")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); template=models.ForeignKey(InspectionTemplate,on_delete=models.PROTECT); driver=models.ForeignKey(Driver,on_delete=models.PROTECT); inspection_type=models.CharField(max_length=20,choices=TYPES); performed_at=models.DateTimeField(default=timezone.now); status=models.CharField(max_length=20,choices=STATUS,default="Draft"); meter_reading=models.ForeignKey(MeterReading,on_delete=models.PROTECT,null=True,blank=True)
    def __str__(self): return f"{self.vehicle} - {self.get_inspection_type_display()} ({self.performed_at:%Y-%m-%d})"
class InspectionResult(TimeStamped):
    RESULTS=[("Pass","Pass"),("Fail","Fail"),("NA","Not applicable")]
    inspection=models.ForeignKey(Inspection,on_delete=models.PROTECT,related_name="results"); item=models.ForeignKey(InspectionItem,on_delete=models.PROTECT); result=models.CharField(max_length=10,choices=RESULTS); comment=models.TextField(blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["inspection","item"],name="uq_inspection_result_item")]
    def clean(self):
        if self.result=="Fail" and not self.comment: raise ValidationError("A failed item requires a comment.")
class Defect(TimeStamped):
    SEVERITY=InspectionItem.SEVERITY; STATUS=[("Open","Open"),("Planned","Planned"),("Resolved","Resolved"),("Verified","Verified")]
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="defects"); inspection_result=models.OneToOneField(InspectionResult,on_delete=models.PROTECT,null=True,blank=True); severity=models.CharField(max_length=20,choices=SEVERITY); status=models.CharField(max_length=20,choices=STATUS,default="Open"); description=models.TextField(); reported_at=models.DateTimeField(default=timezone.now)
    def save(self,*a,**kw):
        super().save(*a,**kw)
        if self.severity=="Critical" and self.status in {"Open","Planned"}: Vehicle.objects.filter(pk=self.vehicle_id).update(status="Unsafe")

class MaintenancePlan(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="maintenance_plans"); name=models.CharField(max_length=120); interval_days=models.PositiveIntegerField(null=True,blank=True); interval_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); interval_hours=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); lead_days=models.PositiveIntegerField(default=30); lead_km=models.DecimalField(max_digits=12,decimal_places=1,default=500,validators=[MinValueValidator(0)]); last_service_date=models.DateField(null=True,blank=True); last_service_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True)
    def clean(self):
        if not any([self.interval_days,self.interval_km,self.interval_hours]): raise ValidationError("Set at least one maintenance interval.")
class ServiceReminder(TimeStamped):
    STATUS=[("DueSoon","Due soon"),("Overdue","Overdue"),("Completed","Completed")]
    maintenance_plan=models.ForeignKey(MaintenancePlan,on_delete=models.PROTECT,related_name="reminders"); status=models.CharField(max_length=20,choices=STATUS); due_date=models.DateField(null=True,blank=True); due_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True); generated_at=models.DateTimeField(default=timezone.now)
    class Meta: constraints=[models.UniqueConstraint(fields=["maintenance_plan","status"],condition=models.Q(status__in=["DueSoon","Overdue"]),name="uq_active_service_reminder")]
class Vendor(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=150); status=models.CharField(max_length=20,default="Active")
    def __str__(self): return self.name
class WorkOrder(TimeStamped):
    STATUS=[("Draft","Draft"),("Open","Open"),("InProgress","In progress"),("PendingApproval","Pending approval"),("Completed","Completed"),("Verified","Verified"),("Cancelled","Cancelled")]; ORIGIN=[("Defect","Defect"),("PM","Preventive maintenance"),("Manual","Manual")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False); organization=models.ForeignKey(Organization,on_delete=models.PROTECT); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,related_name="work_orders"); work_order_no=models.CharField(max_length=30,editable=False); origin_type=models.CharField(max_length=20,choices=ORIGIN,default="Manual"); status=models.CharField(max_length=25,choices=STATUS,default="Draft"); description=models.TextField(); assigned_user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True); vendor=models.ForeignKey(Vendor,on_delete=models.PROTECT,null=True,blank=True); opened_at=models.DateTimeField(default=timezone.now); completed_at=models.DateTimeField(null=True,blank=True); verified_at=models.DateTimeField(null=True,blank=True); currency=models.CharField(max_length=3,default="UGX"); estimated_cost=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)]); requested_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True,related_name="requested_work_orders")
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","work_order_no"],name="uq_wo_org_no")]
    def save(self,*a,**kw):
        if not self.work_order_no:
            prefix=timezone.now().strftime("WO-%Y%m"); last=WorkOrder.objects.filter(organization=self.organization,work_order_no__startswith=prefix).order_by("work_order_no").last(); seq=int(last.work_order_no.rsplit("-",1)[-1])+1 if last else 1; self.work_order_no=f"{prefix}-{seq:05d}"
        super().save(*a,**kw)
    @property
    def editable(self): return self.status not in {"Completed","Verified","Cancelled"}
    @property
    def actual_cost(self):
        labour=sum(x.hours*x.hourly_rate for x in self.labour.all()); parts=sum(x.quantity*x.unit_cost for x in self.parts.all()); other=self.costs.aggregate(v=Sum("amount"))["v"] or 0; return Decimal(labour+parts+other).quantize(Decimal("0.1"))
    def __str__(self): return self.work_order_no
class WorkOrderTask(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="tasks"); defect=models.ForeignKey(Defect,on_delete=models.PROTECT,null=True,blank=True); description=models.TextField(); status=models.CharField(max_length=20,default="Open")
class WorkOrderLabour(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="labour"); technician=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True); hours=models.DecimalField(max_digits=8,decimal_places=2,validators=[MinValueValidator(0)]); hourly_rate=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
class WorkOrderCost(TimeStamped):
    TYPES=[("External","External"),("Miscellaneous","Miscellaneous")]
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="costs"); cost_type=models.CharField(max_length=20,choices=TYPES); description=models.CharField(max_length=200); amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
class ApprovalRule(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); min_amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); required_group=models.ForeignKey("auth.Group",on_delete=models.PROTECT)
class WorkOrderApproval(TimeStamped):
    DECISIONS=[("Approved","Approved"),("Rejected","Rejected")]
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="approvals"); approver=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); decision=models.CharField(max_length=15,choices=DECISIONS); decided_at=models.DateTimeField(default=timezone.now); note=models.TextField(blank=True)
    def clean(self):
        if self.work_order.requested_by_id==self.approver_id: raise ValidationError("A requester cannot approve their own work order.")
class VehicleDowntime(TimeStamped):
    vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,null=True,blank=True); started_at=models.DateTimeField(); ended_at=models.DateTimeField(null=True,blank=True); reason=models.CharField(max_length=200)

class FuelStation(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); name=models.CharField(max_length=120); location=models.CharField(max_length=180,blank=True)
    def __str__(self): return self.name
class FuelCard(TimeStamped):
    card_no_masked=models.CharField(max_length=30,unique=True); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT,null=True,blank=True); status=models.CharField(max_length=20,default="Active")
    def __str__(self): return self.card_no_masked
class FuelImportBatch(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); source_file=models.FileField(upload_to="fuel_imports/%Y/%m/"); status=models.CharField(max_length=20,default="Pending"); imported_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); row_count=models.PositiveIntegerField(default=0); error_count=models.PositiveIntegerField(default=0); reversed_at=models.DateTimeField(null=True,blank=True)
class FuelTransaction(TimeStamped):
    VALIDATION=[("Pending","Pending"),("Confirmed","Confirmed"),("Exception","Exception")]
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); external_ref=models.CharField(max_length=100,null=True,blank=True); import_batch=models.ForeignKey(FuelImportBatch,on_delete=models.PROTECT,null=True,blank=True); vehicle=models.ForeignKey(Vehicle,on_delete=models.PROTECT); driver=models.ForeignKey(Driver,on_delete=models.PROTECT,null=True,blank=True); fuel_card=models.ForeignKey(FuelCard,on_delete=models.PROTECT,null=True,blank=True); station=models.ForeignKey(FuelStation,on_delete=models.PROTECT,null=True,blank=True); transaction_at=models.DateTimeField(); fuel_type=models.CharField(max_length=20); litres=models.DecimalField(max_digits=12,decimal_places=3,validators=[MinValueValidator(Decimal("0.001"))]); unit_price=models.DecimalField(max_digits=18,decimal_places=4,validators=[MinValueValidator(0)]); total_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); odometer_km=models.DecimalField(max_digits=12,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)]); validation_status=models.CharField(max_length=20,choices=VALIDATION,default="Pending")
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","external_ref"],condition=models.Q(external_ref__isnull=False),name="uq_fuel_org_ref")]
    def clean(self):
        if self.odometer_km is not None and self.vehicle.current_odometer_km is not None and self.odometer_km < self.vehicle.current_odometer_km: self.validation_status="Exception"
    @property
    def km_per_litre(self): return None if not self.litres else None
class FuelException(TimeStamped):
    STATUS=[("Open","Open"),("Resolved","Resolved"),("Dismissed","Dismissed")]
    fuel_transaction=models.ForeignKey(FuelTransaction,on_delete=models.PROTECT,related_name="exceptions"); rule_code=models.CharField(max_length=40); status=models.CharField(max_length=20,choices=STATUS,default="Open"); resolution_note=models.TextField(blank=True)

class InventoryItem(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); item_code=models.CharField(max_length=50); description=models.CharField(max_length=200); unit_of_measure=models.CharField(max_length=20); reorder_level=models.DecimalField(max_digits=12,decimal_places=2,default=0,validators=[MinValueValidator(0)]); standard_cost=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","item_code"],name="uq_item_org_code")]
    def __str__(self): return f"{self.item_code} - {self.description}"
class StockLocation(TimeStamped):
    location=models.ForeignKey(Location,on_delete=models.PROTECT); name=models.CharField(max_length=100)
    def __str__(self): return f"{self.location.code} - {self.name}"
class StockMovement(TimeStamped):
    TYPES=[("Receipt","Receipt"),("Issue","Issue"),("Transfer","Transfer"),("Return","Return"),("Adjustment","Adjustment")]
    item=models.ForeignKey(InventoryItem,on_delete=models.PROTECT,related_name="movements"); stock_location=models.ForeignKey(StockLocation,on_delete=models.PROTECT); movement_type=models.CharField(max_length=20,choices=TYPES); quantity=models.DecimalField(max_digits=12,decimal_places=2); unit_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,null=True,blank=True); occurred_at=models.DateTimeField(default=timezone.now); note=models.CharField(max_length=200,blank=True)
    def clean(self):
        if self.quantity==0: raise ValidationError("Quantity cannot be zero.")
        if self.movement_type=="Issue" and not self.work_order: raise ValidationError("A work-order issue must reference a work order.")
        balance=StockMovement.objects.filter(item=self.item,stock_location=self.stock_location).exclude(pk=self.pk).aggregate(v=Sum("quantity"))["v"] or 0
        if balance+self.quantity < 0: raise ValidationError("Insufficient stock.")
class WorkOrderPart(TimeStamped):
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="parts"); item=models.ForeignKey(InventoryItem,on_delete=models.PROTECT); quantity=models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(Decimal("0.01"))]); unit_cost=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)]); stock_movement=models.OneToOneField(StockMovement,on_delete=models.PROTECT)
class Notification(TimeStamped):
    STATUS=[("Pending","Pending"),("Sent","Sent"),("Read","Read"),("Failed","Failed")]
    user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT); type=models.CharField(max_length=40); payload=models.JSONField(default=dict); status=models.CharField(max_length=20,choices=STATUS,default="Pending")
class AuditLog(models.Model):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT); actor_user=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.SET_NULL,null=True,blank=True); entity_type=models.CharField(max_length=80); entity_id=models.UUIDField(null=True,blank=True); action=models.CharField(max_length=40); old_values=models.JSONField(null=True,blank=True); new_values=models.JSONField(null=True,blank=True); occurred_at=models.DateTimeField(default=timezone.now,editable=False)
    class Meta: ordering=["-occurred_at"]
class BackupRun(TimeStamped):
    STATUS=[("Started","Started"),("Succeeded","Succeeded"),("Failed","Failed")]
    started_at=models.DateTimeField(); completed_at=models.DateTimeField(null=True,blank=True); status=models.CharField(max_length=20,choices=STATUS); file_path=models.CharField(max_length=500); size_bytes=models.PositiveBigIntegerField(default=0); restore_tested_at=models.DateTimeField(null=True,blank=True)

class UserProfile(TimeStamped):
    ROLES = [("TenantAdmin", "Tenant Admin"), ("Manager", "Fleet Manager"), ("Operator", "Operator")]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="profile")
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="members")
    role = models.CharField(max_length=20, choices=ROLES, default="Operator")
    def __str__(self): return f"{self.user.username} ({self.organization.name})"




class OrganizationRole(TimeStamped):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="roles")
    name = models.CharField(max_length=80)
    description = models.CharField(max_length=200, blank=True)
    allowed_modules = models.CharField(max_length=250, default="all", blank=True)
    can_create = models.BooleanField(default=True, verbose_name="Can Create Records")
    can_edit = models.BooleanField(default=True, verbose_name="Can Edit Records")
    can_approve = models.BooleanField(default=False, verbose_name="Can Approve Journeys & Work Orders")
    can_import_export = models.BooleanField(default=True, verbose_name="Can Upload & Export CSV")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "name"], name="uq_org_role_name")]

    def __str__(self):
        return f"{self.name} ({self.organization.name})"


class OrganizationMembership(TimeStamped):
    ROLES = [("Admin", "Tenant Admin"), ("Manager", "Fleet Manager"), ("Operator", "Operator")]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="org_memberships")
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="memberships")
    role = models.CharField(max_length=20, choices=ROLES, default="Operator")
    custom_role = models.ForeignKey("OrganizationRole", on_delete=models.SET_NULL, null=True, blank=True, related_name="members", help_text="Optional custom role overriding default module & action permissions")
    is_default = models.BooleanField(default=True)
    allowed_modules = models.CharField(max_length=250, blank=True, default="all", help_text="Comma-separated module keys (e.g. vehicle,driver,inspection,defect,maintenance,workorder,journey,fuel,item,movement,reports) or 'all'")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["user", "organization"], name="uq_user_org_membership")]

    def __str__(self):
        return f"{self.user} @ {self.organization} ({self.role})"


class JourneyPlan(TimeStamped):
    STATUS = [
        ("Draft", "Draft"),
        ("Submitted", "Pending Approval"),
        ("Approved", "Approved / Ready"),
        ("InTransit", "In Transit"),
        ("Completed", "Completed / Arrived"),
        ("Rejected", "Rejected / Hold"),
    ]
    RISK = [("Low", "Low Risk"), ("Medium", "Medium Risk"), ("High", "High Risk")]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    journey_no = models.CharField(max_length=30, editable=False)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="journeys")
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name="journeys")
    origin = models.CharField(max_length=120)
    destination = models.CharField(max_length=120)
    waypoints = models.CharField(max_length=250, blank=True)
    purpose = models.CharField(max_length=200)
    planned_departure = models.DateTimeField()
    estimated_arrival = models.DateTimeField()
    actual_arrival = models.DateTimeField(null=True, blank=True)
    passenger_count = models.PositiveSmallIntegerField(default=0)
    cargo_description = models.CharField(max_length=200, blank=True)
    risk_level = models.CharField(max_length=15, choices=RISK, default="Low")
    night_driving_approved = models.BooleanField(default=False)
    status = models.CharField(max_length=20, choices=STATUS, default="Submitted")
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True, related_name="approved_journeys")
    supervisor_notes = models.TextField(blank=True)

    # Pre-Departure Driver Road Safety Questionnaire (8 Mandatory Checks)
    q_rested_fit = models.BooleanField(default=False, verbose_name="Had at least 7 hours of rest in the last 24h and fit to drive?")
    q_no_alcohol_meds = models.BooleanField(default=False, verbose_name="Free from alcohol, drugs, or drowsy medication?")
    q_permit_valid = models.BooleanField(default=False, verbose_name="Carrying valid driving permit for this vehicle class?")
    q_pretrip_done = models.BooleanField(default=False, verbose_name="Completed vehicle pre-trip inspection with no critical defects?")
    q_seatbelts_cargo = models.BooleanField(default=False, verbose_name="All seatbelts functional and cargo/luggage properly secured?")
    q_route_weather_briefed = models.BooleanField(default=False, verbose_name="Briefed on route blackspots, speed limits, and weather conditions?")
    q_ivms_comms_working = models.BooleanField(default=False, verbose_name="IVMS / panic button / phone communication active and charged?")
    q_no_unauthorized_passengers = models.BooleanField(default=False, verbose_name="Committed to zero unauthorized passengers and zero phone use while driving?")
    driver_declaration_notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "journey_no"], name="uq_journey_org_no")]

    def save(self, *a, **kw):
        if not self.journey_no:
            prefix = timezone.now().strftime("JMP-%Y%m")
            last = JourneyPlan.objects.filter(organization=self.organization, journey_no__startswith=prefix).order_by("journey_no").last()
            seq = int(last.journey_no.rsplit("-", 1)[-1]) + 1 if last else 1
            self.journey_no = f"{prefix}-{seq:05d}"
        super().save(*a, **kw)

    @property
    def safety_score(self):
        checks = [
            self.q_rested_fit, self.q_no_alcohol_meds, self.q_permit_valid,
            self.q_pretrip_done, self.q_seatbelts_cargo, self.q_route_weather_briefed,
            self.q_ivms_comms_working, self.q_no_unauthorized_passengers,
        ]
        return sum(1 for c in checks if c)

    def __str__(self):
        return f"{self.journey_no} | {self.vehicle} ({self.origin} → {self.destination})"


class Customer(TimeStamped):
    STATUS = [("Active", "Active"), ("Inactive", "Inactive")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    customer_code = models.CharField(max_length=30)
    name = models.CharField(max_length=150)
    contact_person = models.CharField(max_length=120, blank=True)
    phone = models.CharField(max_length=40, blank=True)
    email = models.EmailField(blank=True)
    address = models.CharField(max_length=250, blank=True)
    tax_id = models.CharField(max_length=60, blank=True, verbose_name="TIN / Tax ID")
    payment_terms = models.CharField(max_length=60, default="Net 30 Days", blank=True)
    status = models.CharField(max_length=20, choices=STATUS, default="Active")

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "customer_code"], name="uq_customer_org_code")]

    def __str__(self):
        return f"{self.customer_code} - {self.name}"


class TransportOrder(TimeStamped):
    STATUS = [
        ("Draft", "Draft"),
        ("Confirmed", "Confirmed"),
        ("Dispatched", "Dispatched"),
        ("Delivered", "Delivered"),
        ("Invoiced", "Invoiced"),
        ("Cancelled", "Cancelled"),
    ]
    SERVICE_TYPE = [
        ("Cargo", "Cargo / Freight Haulage"),
        ("Passenger", "Staff / Passenger Shuttle"),
        ("Dedicated", "Dedicated Vehicle Hire"),
        ("Project", "Site / Project Logistics"),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    order_no = models.CharField(max_length=30, editable=False)
    customer = models.ForeignKey(Customer, on_delete=models.PROTECT, related_name="orders")
    service_type = models.CharField(max_length=20, choices=SERVICE_TYPE, default="Cargo")
    reference_po = models.CharField(max_length=80, blank=True, verbose_name="Client PO / LPO Ref")
    pickup_location = models.CharField(max_length=150)
    dropoff_location = models.CharField(max_length=150)
    cargo_details = models.TextField(blank=True, verbose_name="Cargo / Passenger Details")
    weight_tonnes = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True, validators=[MinValueValidator(0)])
    scheduled_pickup = models.DateTimeField()
    scheduled_delivery = models.DateTimeField(null=True, blank=True)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, null=True, blank=True, related_name="orders")
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, null=True, blank=True, related_name="orders")
    journey_plan = models.ForeignKey(JourneyPlan, on_delete=models.SET_NULL, null=True, blank=True, related_name="orders")
    currency = models.CharField(max_length=3, default="UGX")
    quoted_amount = models.DecimalField(max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=STATUS, default="Confirmed")
    notes = models.TextField(blank=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization", "order_no"], name="uq_order_org_no")]

    def save(self, *a, **kw):
        if not self.order_no:
            prefix = timezone.now().strftime("ORD-%Y%m")
            last = TransportOrder.objects.filter(organization=self.organization, order_no__startswith=prefix).order_by("order_no").last()
            seq = int(last.order_no.rsplit("-", 1)[-1]) + 1 if last else 1
            self.order_no = f"{prefix}-{seq:05d}"
        super().save(*a, **kw)

    @property
    def editable(self): return self.status not in {"Dispatched", "Delivered", "Invoiced", "Cancelled"}

    def __str__(self):
        return f"{self.order_no} | {self.customer.name} ({self.pickup_location} → {self.dropoff_location})"


class NavigationItem(TimeStamped):
    MODULE_GROUPS = [
        ("assets", "Fleet Assets"),
        ("safety", "Safety & Maintenance"),
        ("operations", "Operations"),
        ("cost", "Cost & Inventory"),
    ]
    module_key = models.CharField(max_length=30, unique=True)
    label = models.CharField(max_length=80)
    url_path = models.CharField(max_length=120)
    group = models.CharField(max_length=20, choices=MODULE_GROUPS, default="operations")
    display_order = models.PositiveIntegerField(default=10)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["group", "display_order", "label"]

    def __str__(self):
        return f"{self.label} ({self.get_group_display()})"

class StatusHistory(TimeStamped):
    ENTITY_TYPES = [("workorder", "Work Order"), ("order", "Customer Order")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    entity_type = models.CharField(max_length=20, choices=ENTITY_TYPES)
    entity_id = models.CharField(max_length=64, db_index=True)
    reference_no = models.CharField(max_length=50, blank=True)
    from_status = models.CharField(max_length=30, blank=True)
    to_status = models.CharField(max_length=30)
    changed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    note = models.CharField(max_length=250, blank=True)
    class Meta:
        ordering = ["-created_at"]
    def __str__(self):
        return f"{self.reference_no}: {self.from_status or 'New'} -> {self.to_status}"

class SavedReport(TimeStamped):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    title = models.CharField(max_length=120)
    report_type = models.CharField(max_length=40)
    status_filter = models.CharField(max_length=40, blank=True)
    date_from = models.DateField(null=True, blank=True)
    date_to = models.DateField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.title} ({self.report_type})"

class ActiveUserSession(TimeStamped):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="active_session")
    session_key = models.CharField(max_length=64, db_index=True)
    browser_hash = models.CharField(max_length=64)

    def __str__(self):
        return f"{self.user} ({self.session_key[:8]}...)"

class DriverCertificate(TimeStamped):
    CERT_TYPES = [
        ("DrivingLicence", "Driving Licence / Permit"),
        ("DefensiveDriving", "Defensive Driving Certificate (DDC)"),
        ("MedicalFitness", "Medical Fitness Certificate"),
        ("SiteInduction", "Site / Client Safety Induction"),
        ("Hazmat", "Hazardous Goods / Dangerous Cargo Permit"),
        ("FirstAid", "First Aid & Fire Safety Certificate"),
        ("Other", "Other Required Certificate"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    driver = models.ForeignKey(Driver, on_delete=models.PROTECT, related_name="certificates")
    certificate_type = models.CharField(max_length=30, choices=CERT_TYPES)
    custom_title = models.CharField(max_length=120, blank=True, help_text="Specify title if 'Other' or additional details")
    certificate_no = models.CharField(max_length=80)
    issuing_authority = models.CharField(max_length=120, blank=True)
    issued_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField()
    document_file = models.FileField(upload_to="driver_certificates/%Y/%m/", null=True, blank=True)
    notes = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["expiry_date"]

    @property
    def is_expired(self):
        return self.expiry_date < timezone.localdate()

    def __str__(self):
        label = self.custom_title if self.certificate_type == "Other" and self.custom_title else self.get_certificate_type_display()
        return f"{label} ({self.certificate_no}) - Exp: {self.expiry_date}"

class VehicleCertificate(TimeStamped):
    CERT_TYPES = [
        ("InsuranceComprehensive", "Comprehensive Motor Insurance"),
        ("InsuranceThirdParty", "Motor Third-Party (MTP) Insurance"),
        ("Roadworthiness", "URA / MoWT Roadworthiness Sticker"),
        ("TechnicalInspection", "Annual Technical Inspection Certificate"),
        ("GoodsInTransit", "Goods-in-Transit / PSV / Commercial Permit"),
        ("FireExtinguisher", "Fire Extinguisher & Safety Calibration"),
        ("Other", "Other Required Vehicle Certificate"),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="certificates")
    certificate_type = models.CharField(max_length=35, choices=CERT_TYPES)
    custom_title = models.CharField(max_length=120, blank=True)
    certificate_no = models.CharField(max_length=80)
    issuing_authority = models.CharField(max_length=120, blank=True)
    issued_date = models.DateField(null=True, blank=True)
    expiry_date = models.DateField()
    document_file = models.FileField(upload_to="vehicle_certificates/%Y/%m/", null=True, blank=True)
    notes = models.CharField(max_length=250, blank=True)

    class Meta:
        ordering = ["expiry_date"]

    def __str__(self):
        label = self.custom_title if self.certificate_type == "Other" and self.custom_title else self.get_certificate_type_display()
        return f"{self.vehicle} - {label} ({self.certificate_no})"

```

### `fleet/report_engine.py`
```python
from decimal import Decimal
from django.db.models import Sum
from .models import (
    Vehicle, Driver, Inspection, Defect, WorkOrder,
    TransportOrder, JourneyPlan, FuelTransaction, InventoryItem, StockMovement
)

REPORT_TYPES = [
    ("vehicles", "Fleet Asset & Odometer Register"),
    ("vehicle_certs", "Vehicle Insurance & Compliance Certificates"),
    ("driver_certs", "Driver Compliance & Safety Certificates"),
    ("drivers", "Driver Compliance & Permit Expiry"),
    ("inspections", "DVIR Vehicle Safety Inspections"),
    ("defects", "Vehicle Defects & Safety Holds"),
    ("workorders", "Maintenance & Work Order Costs"),
    ("orders", "Customer Orders & Dispatch Revenue"),
    ("journeys", "Journey Management & Road Safety"),
    ("fuel", "Fuel Consumption & Spend Ledger"),
    ("inventory", "Spare Parts Stock & Valuation"),
]

def _fmt(val):
    if val is None or val == "":
        return "0.0"
    try:
        return f"{Decimal(str(val)):,.1f}"
    except Exception:
        return str(val)

def build_custom_report(org, rtype, status_filter="", date_from=None, date_to=None):
    headers, rows, summary = [], [], []

    if rtype == "drivers":
        qs = Driver.objects.filter(organization=org) if org else Driver.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(licence_expiry__gte=date_from)
        if date_to: qs = qs.filter(licence_expiry__lte=date_to)
        headers = ["Employee No", "Full Name", "Licence No", "Classes", "Expiry Date", "Status"]
        for d in qs.order_by("full_name"):
            rows.append([d.employee_no, d.full_name, d.licence_no, d.licence_classes or "—", str(d.licence_expiry), d.status])
        summary = [("Total Drivers", str(len(rows))), ("Active Drivers", str(qs.filter(status="Active").count()))]

    elif rtype == "inspections":
        qs = Inspection.objects.filter(vehicle__organization=org) if org else Inspection.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(performed_at__date__gte=date_from)
        if date_to: qs = qs.filter(performed_at__date__lte=date_to)
        headers = ["Date", "Vehicle", "Driver", "Type", "Status"]
        for i in qs.select_related("vehicle", "driver").order_by("-performed_at"):
            rows.append([i.performed_at.strftime("%Y-%m-%d %H:%M"), str(i.vehicle), str(i.driver), i.get_inspection_type_display(), i.status])
        summary = [("Total Inspections", str(len(rows)))]

    elif rtype == "defects":
        qs = Defect.objects.filter(vehicle__organization=org) if org else Defect.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(reported_at__date__gte=date_from)
        if date_to: qs = qs.filter(reported_at__date__lte=date_to)
        headers = ["Reported Date", "Vehicle", "Severity", "Status", "Description"]
        for d in qs.select_related("vehicle").order_by("-reported_at"):
            rows.append([d.reported_at.strftime("%Y-%m-%d"), str(d.vehicle), d.severity, d.status, d.description[:90]])
        summary = [("Total Defects", str(len(rows))), ("Critical Defects", str(qs.filter(severity="Critical").count()))]

    elif rtype == "workorders":
        qs = WorkOrder.objects.filter(organization=org) if org else WorkOrder.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(opened_at__date__gte=date_from)
        if date_to: qs = qs.filter(opened_at__date__lte=date_to)
        headers = ["WO No", "Vehicle", "Origin", "Status", "Est. Cost", "Actual Cost"]
        tot_est, tot_act = Decimal(0), Decimal(0)
        for w in qs.select_related("vehicle").order_by("-opened_at"):
            act = Decimal(w.actual_cost)
            tot_est += w.estimated_cost
            tot_act += act
            rows.append([w.work_order_no, str(w.vehicle), w.origin_type, w.status, _fmt(w.estimated_cost), _fmt(act)])
        summary = [("Work Orders", str(len(rows))), ("Total Estimated", _fmt(tot_est)), ("Total Actual Cost", _fmt(tot_act))]

    elif rtype == "orders":
        qs = TransportOrder.objects.filter(organization=org) if org else TransportOrder.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(scheduled_pickup__date__gte=date_from)
        if date_to: qs = qs.filter(scheduled_pickup__date__lte=date_to)
        headers = ["Order No", "Customer", "Route", "Pickup Date", "Vehicle", "Status", "Quoted Amount"]
        tot_rev = Decimal(0)
        for o in qs.select_related("customer", "vehicle").order_by("-scheduled_pickup"):
            tot_rev += o.quoted_amount
            rows.append([o.order_no, o.customer.name, f"{o.pickup_location} → {o.dropoff_location}", o.scheduled_pickup.strftime("%Y-%m-%d"), str(o.vehicle or "Unassigned"), o.status, _fmt(o.quoted_amount)])
        summary = [("Total Orders", str(len(rows))), ("Total Quoted Revenue", _fmt(tot_rev))]

    elif rtype == "journeys":
        qs = JourneyPlan.objects.filter(organization=org) if org else JourneyPlan.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(planned_departure__date__gte=date_from)
        if date_to: qs = qs.filter(planned_departure__date__lte=date_to)
        headers = ["Journey No", "Vehicle", "Driver", "Route", "Departure", "Risk", "Safety Score", "Status"]
        for j in qs.select_related("vehicle", "driver").order_by("-planned_departure"):
            rows.append([j.journey_no, str(j.vehicle), str(j.driver), f"{j.origin} → {j.destination}", j.planned_departure.strftime("%Y-%m-%d %H:%M"), j.risk_level, f"{j.safety_score}/8", j.status])
        summary = [("Total Journeys", str(len(rows))), ("High Risk / Holds", str(qs.filter(risk_level="High").count()))]

    elif rtype == "fuel":
        qs = FuelTransaction.objects.filter(organization=org) if org else FuelTransaction.objects.all()
        if status_filter: qs = qs.filter(validation_status=status_filter)
        if date_from: qs = qs.filter(transaction_at__date__gte=date_from)
        if date_to: qs = qs.filter(transaction_at__date__lte=date_to)
        headers = ["Ref", "Date", "Vehicle", "Fuel Type", "Litres", "Unit Price", "Total Cost", "Status"]
        tot_l, tot_c = Decimal(0), Decimal(0)
        for f in qs.select_related("vehicle").order_by("-transaction_at"):
            tot_l += f.litres
            tot_c += f.total_cost
            rows.append([f.external_ref, f.transaction_at.strftime("%Y-%m-%d"), str(f.vehicle), f.fuel_type, _fmt(f.litres), _fmt(f.unit_price), _fmt(f.total_cost), f.validation_status])
        summary = [("Transactions", str(len(rows))), ("Total Litres", _fmt(tot_l)), ("Total Fuel Spend", _fmt(tot_c))]

    elif rtype == "inventory":
        qs = InventoryItem.objects.filter(organization=org) if org else InventoryItem.objects.all()
        headers = ["Item Code", "Description", "UoM", "Stock Balance", "Reorder Level", "Unit Cost", "Stock Value"]
        tot_val = Decimal(0)
        for it in qs.order_by("item_code"):
            bal = Decimal(StockMovement.objects.filter(item=it).aggregate(v=Sum("quantity"))["v"] or 0)
            val = bal * it.standard_cost
            tot_val += val
            rows.append([it.item_code, it.description, it.unit_of_measure, _fmt(bal), _fmt(it.reorder_level), _fmt(it.standard_cost), _fmt(val)])
        summary = [("SKU Count", str(len(rows))), ("Total Inventory Value", _fmt(tot_val))]

    else:  # default: vehicles
        rtype = "vehicles"
        qs = Vehicle.objects.filter(organization=org) if org else Vehicle.objects.all()
        if status_filter: qs = qs.filter(status=status_filter)
        if date_from: qs = qs.filter(created_at__date__gte=date_from)
        if date_to: qs = qs.filter(created_at__date__lte=date_to)
        headers = ["Registration / VIN", "Make & Model", "Type", "Site", "Odometer (KM)", "Status"]
        for v in qs.select_related("vehicle_type", "location").order_by("registration_no"):
            rows.append([str(v), f"{v.make} {v.model}", str(v.vehicle_type or "—"), str(v.location), _fmt(v.current_odometer_km), v.status])
        summary = [("Total Vehicles", str(len(rows))), ("Active", str(qs.filter(status="Active").count())), ("Unsafe / Maint.", str(qs.exclude(status="Active").count()))]

    label = dict(REPORT_TYPES).get(rtype, "Custom Fleet Report")
    return {"report_type": rtype, "report_label": label, "headers": headers, "rows": rows, "summary": summary}
REPORT_TO_MODULE = {
    "vehicles": "vehicle",
    "vehicle_certs": "vehicle",
    "driver_certs": "driver",
    "drivers": "driver",
    "inspections": "inspection",
    "defects": "defect",
    "workorders": "workorder",
    "orders": "order",
    "journeys": "journey",
    "fuel": "fuel",
    "inventory": "item",
}

REPORT_CATEGORIES = [
    ("Fleet Assets", [
        ("vehicles", "Fleet Asset & Odometer Register"),
    ("vehicle_certs", "Vehicle Insurance & Compliance Certificates"),
    ("driver_certs", "Driver Compliance & Safety Certificates"),
        ("drivers", "Driver Compliance & Permit Expiry"),
    ]),
    ("Safety & Maintenance", [
        ("inspections", "DVIR Vehicle Safety Inspections"),
        ("defects", "Vehicle Defects & Safety Holds"),
        ("workorders", "Maintenance & Work Order Costs"),
    ]),
    ("Operations & Dispatch", [
        ("journeys", "Journey Management & Road Safety"),
        ("orders", "Customer Orders & Dispatch Revenue"),
    ]),
    ("Cost & Inventory (Management)", [
        ("fuel", "Fuel Consumption & Spend Ledger"),
        ("inventory", "Spare Parts Stock & Valuation"),
    ]),
]

# Financial/cost/revenue reports require Manager/Admin role or can_approve permission
FINANCIAL_REPORTS = {"workorders", "orders", "fuel", "inventory"}

def _user_role_context(request):
    user = getattr(request, "user", None)
    if getattr(user, "is_superuser", False) or getattr(user, "is_staff", False):
        return set(REPORT_TO_MODULE.values()), True, "System Administrator"

    allowed_mods = getattr(request, "allowed_modules", set())
    perms = getattr(request, "perms", {})
    org = getattr(request, "org", None)
    is_privileged = bool(perms.get("can_approve"))
    role_label = "Operator"

    if org and user and user.is_authenticated:
        from .models import OrganizationMembership
        mem = OrganizationMembership.objects.filter(user=user, organization=org).select_related("custom_role").first()
        if mem:
            if mem.custom_role:
                role_label = f"{mem.custom_role.name} ({mem.role})"
            else:
                role_label = mem.role
            if mem.role in {"Admin", "Manager"}:
                is_privileged = True

    return allowed_mods, is_privileged, role_label

def get_allowed_report_categories(request):
    allowed_mods, is_privileged, role_label = _user_role_context(request)
    categories = []
    flat = []
    for cat_name, items in REPORT_CATEGORIES:
        permitted_items = []
        for rkey, rlabel in items:
            if REPORT_TO_MODULE.get(rkey) not in allowed_mods:
                continue
            if rkey in FINANCIAL_REPORTS and not is_privileged:
                continue
            permitted_items.append((rkey, rlabel))
            flat.append((rkey, rlabel))
        if permitted_items:
            categories.append((cat_name, permitted_items))
    return categories, flat, role_label

def get_allowed_report_types(request):
    _, flat, _ = get_allowed_report_categories(request)
    return flat

```

### `fleet/security.py`
```python
"""Small security controls that require no external service or package."""

class SecurityHeadersMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        response.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()")
        response.setdefault("Cross-Origin-Resource-Policy", "same-origin")
        response.setdefault("X-Permitted-Cross-Domain-Policies", "none")
        # Compatible with the current same-origin JS/CSS and live-search endpoint.
        response.setdefault(
            "Content-Security-Policy",
            "default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data:; font-src 'self'; connect-src 'self'; object-src 'none'; "
            "base-uri 'self'; frame-ancestors 'none'; form-action 'self'",
        )
        return response

```

### `fleet/session_guard.py`
```python
import hashlib
from django.contrib import messages
from django.contrib.auth import logout
from django.contrib.auth.signals import user_logged_in
from django.contrib.sessions.models import Session
from django.dispatch import receiver
from django.shortcuts import redirect
from .models import ActiveUserSession


def _compute_browser_hash(request):
    ua = (request.META.get("HTTP_USER_AGENT") or "").strip()
    lang = (request.META.get("HTTP_ACCEPT_LANGUAGE") or "").strip()
    raw = f"{ua}|{lang}".encode("utf-8")
    return hashlib.sha256(raw).hexdigest()


@receiver(user_logged_in)
def enforce_single_session_on_login(sender, request, user, **kwargs):
    if not request.session.session_key:
        request.session.save()
    new_key = request.session.session_key
    b_hash = _compute_browser_hash(request)
    request.session["_browser_hash"] = b_hash

    existing = ActiveUserSession.objects.filter(user=user).first()
    if existing and existing.session_key != new_key:
        Session.objects.filter(session_key=existing.session_key).delete()

    ActiveUserSession.objects.update_or_create(
        user=user,
        defaults={"session_key": new_key, "browser_hash": b_hash},
    )


class SingleBrowserSessionMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            cur_key = request.session.session_key
            cur_hash = _compute_browser_hash(request)
            sess_hash = request.session.get("_browser_hash")
            record = ActiveUserSession.objects.filter(user=request.user).first()

            # Terminate session if another browser logged in OR if session/URL was copied to a different browser
            invalid_session = (
                not record
                or record.session_key != cur_key
                or record.browser_hash != cur_hash
                or (sess_hash and sess_hash != cur_hash)
            )
            if invalid_session:
                if cur_key:
                    Session.objects.filter(session_key=cur_key).delete()
                logout(request)
                messages.warning(request, "Your session ended because it was opened in another browser or window. Please sign in again.")
                return redirect("login")

        return self.get_response(request)

```

### `fleet/status_flow.py`
```python
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from .models import StatusHistory

WORKORDER_FLOW = ["Draft", "Open", "InProgress", "PendingApproval", "Completed", "Verified"]
ORDER_FLOW = ["Draft", "Confirmed", "Dispatched", "Delivered", "Invoiced"]

def log_status_change(org, kind, obj, old_status, new_status, user, note=""):
    if kind not in {"workorder", "order"} or old_status == new_status:
        return
    ref = getattr(obj, "work_order_no", None) or getattr(obj, "order_no", str(obj.pk))
    StatusHistory.objects.create(
        organization=org or obj.organization, entity_type=kind, entity_id=str(obj.pk),
        reference_no=ref, from_status=old_status or "", to_status=new_status,
        changed_by=user if getattr(user, "is_authenticated", False) else None, note=note[:250],
    )

def get_progress_context(kind, obj):
    flow = WORKORDER_FLOW if kind == "workorder" else (ORDER_FLOW if kind == "order" else None)
    if not flow:
        return {"status_steps": [], "next_status": None, "status_history": None, "status_choices": []}
    cur = flow.index(obj.status) if obj.status in flow else -1
    steps = [(st, "done" if i < cur else ("current" if i == cur else "upcoming")) for i, st in enumerate(flow)]
    nxt = flow[cur + 1] if 0 <= cur < len(flow) - 1 else None
    hist = StatusHistory.objects.filter(entity_type=kind, entity_id=str(obj.pk)).select_related("changed_by")
    choices = list(obj.STATUS)
    if getattr(obj, "status", "") != "Draft":
        choices = [(v, l) for v, l in choices if v != "Draft"]
    return {"status_steps": steps, "next_status": nxt, "status_history": hist, "status_choices": choices}

```

### `fleet/tenancy.py`
```python
import uuid
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.conf import settings
from django.core.cache import cache
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.http import require_POST
from .models import Organization, OrganizationMembership, NavigationItem

ALL_MODULES = {
    "vehicle", "driver", "inspection", "defect", "maintenance",
    "workorder", "journey", "customer", "order", "fuel", "item", "movement", "reports", "procurement",
    "workshop"
}


def is_admin_user(user):
    return bool(user and user.is_authenticated and (user.is_superuser or user.is_staff))


class TenantLoginView(LoginView):
    template_name = "registration/login.html"

    def _client_ip(self):
        return self.request.META.get("REMOTE_ADDR", "unknown")

    def _rate_key(self):
        username = (self.request.POST.get("username") or "").strip().lower()[:150]
        return f"login-fail:{self._client_ip()}:{username}"

    def post(self, request, *args, **kwargs):
        key = self._rate_key()
        state = cache.get(key, {"count": 0})
        if state.get("count", 0) >= settings.LOGIN_FAILURE_LIMIT:
            response = HttpResponse(
                "Too many failed sign-in attempts. Try again in 15 minutes.",
                status=429,
                content_type="text/plain; charset=utf-8",
            )
            response["Retry-After"] = str(settings.LOGIN_COOLOFF_SECONDS)
            return response
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx["organizations"] = Organization.objects.order_by("name")
        return ctx

    def form_invalid(self, form):
        key = self._rate_key()
        state = cache.get(key, {"count": 0})
        state["count"] = state.get("count", 0) + 1
        cache.set(key, state, timeout=settings.LOGIN_COOLOFF_SECONDS)
        return super().form_invalid(form)

    def form_valid(self, form):
        cache.delete(self._rate_key())
        user = form.get_user()
        org_id = (self.request.POST.get("organization") or "").strip()

        if org_id == "all":
            if not user.is_superuser:
                form.add_error(None, "All Organizations is available to superusers only.")
                return self.form_invalid(form)
            response = super().form_valid(form)
            self.request.session.pop("active_org_id", None)
            self.request.session["active_org_name"] = "All Organizations"
            self.request.session["all_organizations"] = True
            return response

        org = Organization.objects.filter(pk=org_id).first() if org_id else None
        if not org:
            form.add_error(None, "Please select an organization to sign into.")
            return self.form_invalid(form)

        if not is_admin_user(user):
            is_member = OrganizationMembership.objects.filter(user=user, organization=org).exists()
            if not is_member:
                form.add_error(None, f"Your account does not have access to {org.name}.")
                return self.form_invalid(form)

        response = super().form_valid(form)
        self.request.session["active_org_id"] = str(org.pk)
        self.request.session["active_org_name"] = org.name
        self.request.session["all_organizations"] = False
        return response


@login_required
def switch_organization(request):
    if request.method != "POST":
        return redirect("dashboard")
    if not request.user.is_superuser:
        raise PermissionDenied("Only superusers can switch organizations.")

    raw_val = (request.POST.get("organization_id") or request.POST.get("org_id") or "").strip()
    if not raw_val:
        for k, v in request.POST.items():
            if k != "csrfmiddlewaretoken" and v.strip():
                raw_val = v.strip()
                break

    if raw_val.lower() == "all":
        if not request.user.is_superuser:
            raise PermissionDenied("All Organizations is available to superusers only.")
        request.session.pop("active_org_id", None)
        request.session["active_org_name"] = "All Organizations"
        request.session["all_organizations"] = True
        messages.success(request, "Switched active workspace to All Organizations.")
        return redirect("dashboard")

    org = None
    try:
        parsed_uuid = uuid.UUID(raw_val)
        org = Organization.objects.filter(pk=parsed_uuid).first()
    except (ValueError, TypeError):
        if raw_val:
            org = Organization.objects.filter(name__iexact=raw_val).first()

    if not org:
        messages.error(request, "Please select a valid organization.")
        return redirect(request.META.get("HTTP_REFERER") or "dashboard")

    request.session["active_org_id"] = str(org.pk)
    request.session["active_org_name"] = org.name
    request.session["all_organizations"] = False
    messages.success(request, f"Switched active workspace to {org.name}.")
    return redirect(request.META.get("HTTP_REFERER") or "dashboard")



def build_nav_groups(request):
    group_defs = [
        ("assets", "Fleet Assets"),
        ("safety", "Safety & Maintenance"),
        ("operations", "Operations"),
        ("cost", "Cost & Inventory"),
    ]
    allowed = getattr(request, "allowed_modules", set())
    items = list(NavigationItem.objects.filter(is_active=True))
    groups = []
    for g_key, g_title in group_defs:
        visible = [it for it in items if it.group == g_key and (is_admin_user(request.user) or it.module_key in allowed)]
        if visible:
            has_active = any((it.url_path or '').strip() not in ('', '/') and (request.path == it.url_path or request.path.startswith(it.url_path.rstrip('/') + '/')) for it in visible)
            groups.append({"key": g_key, "title": g_title, "items": visible, "has_active": has_active})
    return groups


class TenantMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.org = None
        request.is_all_orgs = False
        request.can_switch_org = False
        request.all_orgs = []
        request.allowed_modules = set()
        request.perms = {"can_create": False, "can_edit": False, "can_approve": False, "can_import_export": False}

        if request.user.is_authenticated:
            admin_flag = is_admin_user(request.user)
            request.can_switch_org = admin_flag
            if admin_flag:
                request.all_orgs = list(Organization.objects.order_by("name"))

            # All Organizations is an aggregate, read-oriented workspace reserved
            # for Django superusers. Staff users remain scoped to one organization.
            if request.user.is_superuser:
                request.is_all_orgs = bool(request.session.get("all_organizations", False))
            else:
                request.session.pop("all_organizations", None)

            org_id = request.session.get("active_org_id")
            if org_id and not request.is_all_orgs:
                request.org = Organization.objects.filter(pk=org_id).first()
                if request.org is None:
                    request.session.pop("active_org_id", None)
                    request.session.pop("active_org_name", None)

            mem = None
            if request.org:
                mem = OrganizationMembership.objects.filter(
                    user=request.user, organization=request.org
                ).first()

            if not request.is_all_orgs and (
                not request.org or (not mem and not admin_flag)
            ):
                mem = OrganizationMembership.objects.filter(user=request.user).select_related("organization").first()
                if mem:
                    request.org = mem.organization
                elif admin_flag:
                    request.org = (
                        Organization.objects.filter(name="ApexFleet").first()
                        or Organization.objects.order_by("name").first()
                    )
                if request.org:
                    request.session["active_org_id"] = str(request.org.pk)
                    request.session["active_org_name"] = request.org.name
                    request.session["all_organizations"] = False

            if request.is_all_orgs:
                request.session.pop("active_org_id", None)
                request.session["active_org_name"] = "All Organizations"

            if request.user.is_superuser:
                # A superuser has full control after selecting a single organization.
                # All Organizations remains aggregate/read-only to prevent ambiguous cross-tenant writes.
                request.allowed_modules = set(ALL_MODULES)
                request.perms = {"can_create": True, "can_edit": True, "can_approve": True, "can_import_export": True}
                request.can_switch_org = True
                request.all_orgs = list(Organization.objects.order_by("name"))
            elif admin_flag:
                request.allowed_modules = set(ALL_MODULES)
                request.perms = {"can_create": True, "can_edit": True, "can_approve": True, "can_import_export": True}
            elif mem:
                crole = getattr(mem, "custom_role", None)
                raw = (crole.allowed_modules if crole else mem.allowed_modules or "").strip().lower()
                if not raw or raw == "all":
                    request.allowed_modules = set(ALL_MODULES)
                else:
                    request.allowed_modules = {m.strip() for m in raw.split(",") if m.strip() in ALL_MODULES}
                if crole:
                    request.perms = {
                        "can_create": crole.can_create,
                        "can_edit": crole.can_edit,
                        "can_approve": crole.can_approve,
                        "can_import_export": crole.can_import_export,
                    }
                else:
                    is_mgr = mem.role in {"Admin", "Manager"}
                    request.perms = {"can_create": True, "can_edit": True, "can_approve": is_mgr, "can_import_export": is_mgr}

            request.nav_groups = build_nav_groups(request)
        else:
            request.nav_groups = []

        return self.get_response(request)

```

### `fleet/urls.py`
```python
from django.urls import path
from . import views
from .tenancy import switch_organization
from .driver_certs import driver_certificates
from .vehicle_certs import vehicle_certificates

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("switch-org/", switch_organization, name="switch_organization"),
    path("api/live-search/", views.live_search, name="live_search"),
    path("import/<str:kind>/", views.batch_upload, name="batch_upload"),
    path("import/<str:kind>/sample/", views.batch_sample_csv, name="batch_sample_csv"),
    path("module/inspection/new/", views.inspection_create, name="inspection_new"),
    path("module/journey/new/", views.journey_edit, name="journey_new"),
    path("module/journey/<str:pk>/edit/", views.journey_edit, name="journey_edit"),
    path("module/driver/<str:pk>/certificates/", driver_certificates, name="driver_certificates"),
    path("module/vehicle/<str:pk>/certificates/", vehicle_certificates, name="vehicle_certificates"),
    path("module/<str:kind>/", views.module_list, name="module_list"),
    path("module/<str:kind>/new/", views.edit, name="module_new"),
    path("module/<str:kind>/<str:pk>/", views.module_detail, name="module_detail"),
    path("module/<str:kind>/<str:pk>/status/", views.advance_status, name="advance_status"),
    path("module/<str:kind>/<str:pk>/edit/", views.edit, name="module_edit"),
    path("module/<str:kind>/<str:pk>/delete/", views.module_delete, name="module_delete"),
    path("reports/", views.reports, name="reports"),
    path("export/<str:kind>/", views.export_csv, name="export_csv"),
]

```

### `fleet/validators.py`
```python
import re
from django.core.exceptions import ValidationError


class StrongSixCharPasswordValidator:
    """Requires at least 6 characters including letters, numbers, and a special character."""

    def validate(self, password, user=None):
        if len(password) < 6:
            raise ValidationError("Password must be at least 6 characters long.")
        if not re.search(r"[A-Za-z]", password):
            raise ValidationError("Password must contain at least one letter (A-Z or a-z).")
        if not re.search(r"\d", password):
            raise ValidationError("Password must contain at least one number (0-9).")
        if not re.search(r"[^A-Za-z0-9]", password):
            raise ValidationError("Password must contain at least one special character (e.g. @, #, $, %, !, *).")

    def get_help_text(self):
        return "Your password must be at least 6 characters long and include letters, numbers, and at least one special character."

```

### `fleet/vehicle_certs.py`
```python
from datetime import date
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .models import Vehicle, VehicleCertificate
from .audit import record_audit


@login_required
def vehicle_certificates(request, pk):
    if not (request.user.is_superuser or request.user.is_staff or "vehicle" in getattr(request, "allowed_modules", set())):
        raise PermissionDenied("You do not have permission to manage vehicle certificates.")

    org = getattr(request, "org", None)
    qs = Vehicle.objects.filter(organization=org) if org else Vehicle.objects.all()
    vehicle = get_object_or_404(qs, pk=pk)

    if request.method == "POST":
        if getattr(request, "is_all_orgs", False) or org is None:
            messages.error(request, "All Organizations is read-only. Select one organization first.")
            return redirect("module_detail", kind="vehicle", pk=vehicle.pk)
        perms = getattr(request, "perms", {})
        if not (request.user.is_superuser or request.user.is_staff or perms.get("can_create") or perms.get("can_edit")):
            raise PermissionDenied("Your role does not allow adding vehicle certificates.")

        cert_type = (request.POST.get("certificate_type") or "InsuranceComprehensive").strip()
        custom_title = (request.POST.get("custom_title") or "").strip()
        cert_no = (request.POST.get("certificate_no") or "").strip()
        issuer = (request.POST.get("issuing_authority") or "").strip()
        issued_raw = (request.POST.get("issued_date") or "").strip()
        expiry_raw = (request.POST.get("expiry_date") or "").strip()
        try:
            issued_date = date.fromisoformat(issued_raw) if issued_raw else None
            expiry_date = date.fromisoformat(expiry_raw) if expiry_raw else None
        except ValueError:
            issued_date = None
            expiry_date = None
        notes = (request.POST.get("notes") or "").strip()
        doc_file = request.FILES.get("document_file")

        if not cert_no or not expiry_date:
            messages.error(request, "Certificate / Policy Number and Expiry Date are required.")
        else:
            cert = VehicleCertificate.objects.create(
                vehicle=vehicle,
                certificate_type=cert_type,
                custom_title=custom_title[:120],
                certificate_no=cert_no[:80],
                issuing_authority=issuer[:120],
                issued_date=issued_date,
                expiry_date=expiry_date,
                document_file=doc_file,
                notes=notes[:250],
            )
            record_audit(request, cert, "CREATE", {}, {"vehicle": str(vehicle), "certificate": str(cert)})
            messages.success(request, f"Added {cert.get_certificate_type_display()} for {vehicle.registration_no}.")
            return redirect("vehicle_certificates", pk=vehicle.pk)

    today = timezone.localdate()
    soon_cutoff = today + timezone.timedelta(days=30)
    certs = list(vehicle.certificates.all())

    return render(request, "fleet/vehicle_certificates.html", {
        "title": f"Vehicle Certificates — {vehicle.registration_no}",
        "vehicle": vehicle,
        "certs": certs,
        "cert_types": VehicleCertificate.CERT_TYPES,
        "today": today,
        "soon_cutoff": soon_cutoff,
    })

```

### `fleet/views.py`
```python
from .audit import record_audit, _serialize_instance, _to_uuid_or_namespace
import csv, io
from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied, ValidationError
from django.db.models import Sum, Q as _Q
from django.utils import timezone
from decimal import Decimal
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404,redirect,render
from django.urls import reverse
from django.views.decorators.http import require_http_methods
from .forms import *
from .models import *

def _tenant_qs(model, tenant):
    field_names = {f.name for f in model._meta.fields}
    if "organization" in field_names:
        return model.objects.filter(organization=tenant)
    if "vehicle" in field_names:
        return model.objects.filter(vehicle__organization=tenant)
    if "item" in field_names:
        return model.objects.filter(item__organization=tenant)
    return model.objects.all()

CONFIG={
"vehicle":(Vehicle,VehicleForm,"Vehicles"),"driver":(Driver,DriverForm,"Drivers"),"workorder":(WorkOrder,WorkOrderForm,"Work orders"),
"inspection":(Inspection,InspectionForm,"Inspections"),"defect":(Defect,DefectForm,"Defects"),"maintenance":(MaintenancePlan,MaintenancePlanForm,"Maintenance plans"),
"fuel":(FuelTransaction,FuelTransactionForm,"Fuel transactions"),"item":(InventoryItem,InventoryItemForm,"Inventory items"),"movement":(StockMovement,StockMovementForm,"Stock movements"),"journey":(JourneyPlan,JourneyPlanForm,"Journey plans"),"customer":(Customer,CustomerForm,"Customers"),"order":(TransportOrder,TransportOrderForm,"Orders")}
@login_required
def dashboard(request):
    org = getattr(request, "org", None)
    today = timezone.localdate()
    soon = today + timezone.timedelta(days=30)

    v_qs = _scope_org(Vehicle.objects.all(), request)
    d_qs = _scope_org(Driver.objects.all(), request)
    wo_qs = _scope_org(WorkOrder.objects.all(), request)
    ord_qs = _scope_org(TransportOrder.objects.all(), request)
    def_qs = _scope_org(Defect.objects.all(), request)
    item_qs = _scope_org(InventoryItem.objects.all(), request)
    rem_qs = ServiceReminder.objects.filter(maintenance_plan__vehicle__organization=org) if org else ServiceReminder.objects.all()

    overdue_pm = rem_qs.filter(status="Overdue").count()
    duesoon_pm = rem_qs.filter(status="DueSoon").count()

    out_of_stock, low_stock_cnt, low_list = 0, 0, []
    for i in item_qs[:150]:
        bal = StockMovement.objects.filter(item=i).aggregate(v=Sum("quantity"))["v"] or 0
        if bal <= 0:
            out_of_stock += 1
            low_list.append((i, bal))
        elif bal <= i.reorder_level:
            low_stock_cnt += 1
            low_list.append((i, bal))

    expired_drv = d_qs.filter(licence_expiry__lt=today).count()
    expiring_drv = d_qs.filter(licence_expiry__gte=today, licence_expiry__lte=soon).count()

    # Actionable Maintenance & Defect Queue (like "Issue WO" rows)
    due_queue = []
    for r in rem_qs.filter(status__in=["Overdue", "DueSoon"]).select_related("maintenance_plan__vehicle")[:6]:
        veh = r.maintenance_plan.vehicle
        due_queue.append({
            "vehicle": veh,
            "reason": f"{r.status} ({r.maintenance_plan.name})",
            "is_urgent": r.status == "Overdue",
        })
    for df in def_qs.filter(status__in=["Open", "Planned"]).select_related("vehicle")[:6]:
        due_queue.append({
            "vehicle": df.vehicle,
            "reason": f"{df.severity} Defect ({df.description[:38]}...)" if len(df.description) > 38 else f"{df.severity} Defect ({df.description})",
            "is_urgent": df.severity in {"Critical", "Major"},
        })

    # Donut Chart Metrics
    wo_open = wo_qs.filter(status__in=["Draft", "Open"]).count()
    wo_prog = wo_qs.filter(status__in=["InProgress", "PendingApproval"]).count()
    wo_tot = wo_open + wo_prog
    wo_open_pct = int(round((wo_open / wo_tot) * 100)) if wo_tot else 50

    ord_conf = ord_qs.filter(status__in=["Draft", "Confirmed"]).count()
    ord_disp = ord_qs.filter(status="Dispatched").count()
    ord_tot = ord_conf + ord_disp
    ord_conf_pct = int(round((ord_conf / ord_tot) * 100)) if ord_tot else 50

    # 6-Month Fleet Spend Bar Chart (Fuel + Completed Maintenance)
    monthly_bars = []
    for m_offset in range(5, -1, -1):
        target = today.replace(day=1) - timezone.timedelta(days=m_offset * 28)
        yr, mo = target.year, target.month
        f_cost = FuelTransaction.objects.filter(
            **({"organization": org} if org else {}),
            transaction_at__year=yr, transaction_at__month=mo
        ).aggregate(v=Sum("total_cost"))["v"] or 0
        m_cost = WorkOrderCost.objects.filter(
            **({"work_order__organization": org} if org else {}),
            work_order__opened_at__year=yr, work_order__opened_at__month=mo
        ).aggregate(v=Sum("amount"))["v"] or 0
        total_m = float(f_cost) + float(m_cost)
        monthly_bars.append({"label": f"{mo:02d}/{str(yr)[2:]}", "amount": total_m})
    max_bar = max([b["amount"] for b in monthly_bars] + [1.0])
    for b in monthly_bars:
        b["height_pct"] = max(6, int(round((b["amount"] / max_bar) * 100))) if b["amount"] > 0 else 4

    return render(request, "fleet/dashboard.html", {
        "title": "Control Center",
        "vehicles": v_qs.count(),
        "unsafe": v_qs.filter(status="Unsafe").count(),
        "drivers": d_qs.filter(status="Active").count(),
        "overdue_pm": overdue_pm,
        "duesoon_pm": duesoon_pm,
        "due_total": overdue_pm + duesoon_pm,
        "out_of_stock": out_of_stock,
        "low_stock_cnt": low_stock_cnt,
        "inv_low_total": out_of_stock + low_stock_cnt,
        "expired_drv": expired_drv,
        "expiring_drv": expiring_drv,
        "drv_due_total": expired_drv + expiring_drv,
        "low_stock": low_list[:5],
        "due_queue": due_queue[:8],
        "wo_open": wo_open,
        "wo_prog": wo_prog,
        "wo_tot": wo_tot,
        "wo_open_pct": wo_open_pct,
        "ord_conf": ord_conf,
        "ord_disp": ord_disp,
        "ord_tot": ord_tot,
        "ord_conf_pct": ord_conf_pct,
        "monthly_bars": monthly_bars,
    })

def _require_active_org_for_write(request, kind=None):
    """Every mutation must resolve to exactly one tenant."""
    org = getattr(request, "org", None)
    if getattr(request, "is_all_orgs", False) or org is None:
        messages.error(request, "All Organizations is read-only. Select one organization before changing records.")
        return None, redirect("module_list", kind=kind) if kind in CONFIG else redirect("dashboard")
    return org, None


def _check_module_access(request, kind):
    if getattr(request.user, "is_superuser", False) or getattr(request.user, "is_staff", False):
        return
    allowed = getattr(request, "allowed_modules", set())
    if kind not in allowed:
        raise PermissionDenied("You do not have permission to access this module in the active organization.")

def _scope_org(qs, request):
    org = getattr(request, "org", None)
    if not org:
        return qs
    field_names = {f.name for f in qs.model._meta.fields}
    if "organization" in field_names:
        return qs.filter(organization=org)
    if "vehicle" in field_names:
        return qs.filter(vehicle__organization=org)
    if "driver" in field_names:
        return qs.filter(driver__organization=org)
    if "item" in field_names:
        return qs.filter(item__organization=org)
    return qs


@login_required
def live_search(request):
    """Tenant-scoped, permission-aware live search across visible fleet modules."""
    term = (request.GET.get("q") or "").strip()
    if len(term) < 2:
        return JsonResponse({"query": term, "results": [], "minimum": 2})

    allowed = set(getattr(request, "allowed_modules", []) or [])
    is_admin = request.user.is_superuser or request.user.is_staff
    results = []

    # Include matching module pages from NavigationItem so users can search pages by name
    for nav in NavigationItem.objects.filter(is_active=True, label__icontains=term).order_by("group", "display_order"):
        if is_admin or not nav.module_key or nav.module_key in allowed:
            results.append({
                "label": nav.label,
                "subtitle": f"Module Page • {nav.get_group_display()}",
                "url": nav.url_path,
            })

    for kind, (model, _form, title) in CONFIG.items():
        if not is_admin and kind not in allowed:
            continue

        query = _Q()
        searchable = False
        for field in model._meta.fields:
            if field.get_internal_type() in {"CharField", "TextField", "EmailField"}:
                query |= _Q(**{f"{field.name}__icontains": term})
                searchable = True
            elif field.name == "vehicle":
                query |= (
                    _Q(vehicle__registration_no__icontains=term)
                    | _Q(vehicle__make__icontains=term)
                    | _Q(vehicle__model__icontains=term)
                )
                searchable = True
            elif field.name == "driver":
                query |= (
                    _Q(driver__full_name__icontains=term)
                    | _Q(driver__employee_no__icontains=term)
                )
                searchable = True
            elif field.name == "item":
                query |= (
                    _Q(item__item_code__icontains=term)
                    | _Q(item__description__icontains=term)
                )
                searchable = True

        if not searchable:
            continue

        rows = _scope_org(model.objects.all(), request).filter(query).distinct()[:6]
        for row in rows:
            status = getattr(row, "status", "") or ""
            subtitle_parts = [title.rstrip("s")]
            if status:
                subtitle_parts.append(str(status))
            results.append({
                "kind": kind,
                "module": title,
                "label": str(row),
                "subtitle": " · ".join(subtitle_parts),
                "url": reverse("module_detail", kwargs={"kind": kind, "pk": row.pk}),
            })
            if len(results) >= 30:
                break
        if len(results) >= 30:
            break

    response = JsonResponse({"query": term, "results": results, "count": len(results)})
    response["Cache-Control"] = "no-store"
    return response

@login_required
def module_list(request, kind):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)

    q = (request.GET.get("q") or "").strip()
    status_val = (request.GET.get("status") or "").strip()
    sort_val = (request.GET.get("sort") or "-created_at").strip()

    if q:
        query = _Q()
        for f in model._meta.fields:
            if f.get_internal_type() in {"CharField", "TextField"}:
                query |= _Q(**{f"{f.name}__icontains": q})
            elif f.name == "vehicle":
                query |= _Q(vehicle__registration_no__icontains=q) | _Q(vehicle__make__icontains=q)
            elif f.name == "driver":
                query |= _Q(driver__full_name__icontains=q) | _Q(driver__employee_no__icontains=q)
            elif f.name == "item":
                query |= _Q(item__item_code__icontains=q) | _Q(item__description__icontains=q)
        qs = qs.filter(query)

    status_choices = []
    status_field = next((f for f in model._meta.fields if f.name == "status"), None)
    if status_field and getattr(status_field, "choices", None):
        status_choices = list(status_field.choices)
        if status_val:
            qs = qs.filter(status=status_val)

    allowed_sorts = {"-created_at", "created_at", "-updated_at", "updated_at"}
    if sort_val not in allowed_sorts:
        sort_val = "-created_at"
    qs = qs.order_by(sort_val)

    return render(request, "fleet/module_list.html", {
        "title": title,
        "rows": qs[:500],
        "kind": kind,
        "q": q,
        "status_val": status_val,
        "status_choices": status_choices,
        "sort_val": sort_val,
        "total_count": qs.count(),
    })

@login_required
@require_http_methods(["GET", "POST"])
def edit(request, kind, pk=None):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    model, form_cls, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk) if pk else None
    perms = getattr(request, "perms", {})
    is_admin = request.user.is_superuser or request.user.is_staff
    if obj and not (is_admin or perms.get("can_edit")):
        raise PermissionDenied("Your role does not allow editing records.")
    if not obj and not (is_admin or perms.get("can_create")):
        raise PermissionDenied("Your role does not allow creating records.")
    if obj and hasattr(obj, "editable") and not obj.editable:
        raise PermissionDenied("This record is locked in its current status and cannot be edited.")
    if isinstance(obj, WorkOrder) and not obj.editable:
        raise PermissionDenied("Completed or closed work orders cannot be edited.")

    if kind == "workorder":
        form = form_cls(request.POST or None, request.FILES or None, instance=obj, organization=org)
    else:
        form = form_cls(request.POST or None, request.FILES or None, instance=obj, organization=org) if kind == "workorder" else form_cls(request.POST or None, request.FILES or None, instance=obj)

    # Hide organization field from user — system assigns request.org automatically
    if "organization" in form.fields:
        del form.fields["organization"]

    # Also scope foreign-key dropdowns on the form to the active organization
    if org:
        for fname, field in form.fields.items():
            if hasattr(field, "queryset") and field.queryset is not None:
                rel_fields = {f.name for f in field.queryset.model._meta.fields}
                if "organization" in rel_fields:
                    field.queryset = field.queryset.filter(organization=org)
                elif "vehicle" in rel_fields:
                    field.queryset = field.queryset.filter(vehicle__organization=org)
                elif "location" in rel_fields:
                    field.queryset = field.queryset.filter(location__organization=org)

    if request.method == "POST" and form.is_valid():
        row = form.save(commit=False)
        if hasattr(row, "organization_id"):
            row.organization = org
        if isinstance(row, WorkOrder) and not row.requested_by_id:
            row.requested_by = request.user
        try:
            row.full_clean()
            row.save()
            if isinstance(row, WorkOrder):
                from release4.models import WorkOrderTechnicianAssignment
                selected = list(form.cleaned_data.get("assigned_mechanics") or [])
                selected_ids = {t.pk for t in selected}
                WorkOrderTechnicianAssignment.objects.filter(work_order=row).exclude(technician_id__in=selected_ids).update(active=False)
                for index, technician in enumerate(selected):
                    assignment, _ = WorkOrderTechnicianAssignment.objects.get_or_create(
                        work_order=row, technician=technician,
                        defaults={"assigned_by": request.user, "lead_mechanic": index == 0, "active": True},
                    )
                    assignment.assigned_by = request.user
                    assignment.lead_mechanic = index == 0
                    assignment.active = True
                    assignment.full_clean()
                    assignment.save()
        except (ValidationError, ValueError) as exc:
            form.add_error(None, exc)
        else:
            messages.success(request, f"{title[:-1]} saved.")
            if kind == "vehicle" and not obj:
                messages.info(request, "Now upload the vehicle's Insurance, Roadworthiness, and Inspection certificates.")
                return redirect("vehicle_certificates", pk=row.pk)
            if kind == "driver" and not obj:
                messages.info(request, "Now upload the driver's Driving Licence, Defensive Driving, and Medical certificates.")
                return redirect("driver_certificates", pk=row.pk)
            return redirect("module_list", kind=kind)

    return render(request, "fleet/form.html", {
        "form": form,
        "title": f"{'Edit' if obj else 'New'} {title[:-1]}",
    })

from .report_engine import REPORT_TYPES, build_custom_report, get_allowed_report_categories

@login_required
def reports(request):
    _check_module_access(request, "reports")
    org = getattr(request, "org", None)

    if request.method == "POST":
        action = request.POST.get("action")
        if action == "save_preset" and org:
            title = (request.POST.get("preset_title") or "").strip()
            if title:
                SavedReport.objects.create(
                    organization=org,
                    created_by=request.user,
                    title=title[:120],
                    report_type=request.POST.get("type", "vehicles"),
                    status_filter=(request.POST.get("status") or "").strip(),
                    date_from=request.POST.get("date_from") or None,
                    date_to=request.POST.get("date_to") or None,
                )
                messages.success(request, f"Saved custom report '{title}'.")
        elif action == "delete_preset" and org:
            SavedReport.objects.filter(organization=org, pk=request.POST.get("preset_id")).delete()
            messages.success(request, "Removed saved report preset.")
        return redirect(request.get_full_path())

    report_categories, allowed_report_types, user_role_label = get_allowed_report_categories(request)
    allowed_keys = {key for key, _label in allowed_report_types}
    rtype = (request.GET.get("type") or "vehicles").strip()
    if rtype not in allowed_keys:
        rtype = next(iter(allowed_keys), "vehicles")
    status_filter = (request.GET.get("status") or "").strip()
    date_from = (request.GET.get("date_from") or "").strip() or None
    date_to = (request.GET.get("date_to") or "").strip() or None

    report_data = build_custom_report(org, rtype, status_filter, date_from, date_to)

    if request.GET.get("format") == "csv":
        if not (request.user.is_superuser or request.user.is_staff or getattr(request, "perms", {}).get("can_import_export")):
            raise PermissionDenied("Your role does not allow exporting reports to CSV.")
        resp = HttpResponse(content_type="text/csv")
        resp["Content-Disposition"] = f'attachment; filename="apexfleet_{rtype}_report.csv"'
        w = csv.writer(resp)
        w.writerow(report_data["headers"])
        for r in report_data["rows"]:
            w.writerow(r)
        return resp

    saved_presets = SavedReport.objects.filter(organization=org) if org else SavedReport.objects.none()
    return render(request, "fleet/reports.html", {
        "title": "Custom Reports & Analytics",
        "report_types": allowed_report_types,
        "report_categories": report_categories,
        "user_role_label": user_role_label,
        "status_filter": status_filter,
        "date_from": date_from or "",
        "date_to": date_to or "",
        "saved_presets": saved_presets,
        **report_data,
    })

@login_required
def export_csv(request, kind):
    if kind not in CONFIG: raise PermissionDenied
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_import_export")):
        raise PermissionDenied("Your role does not allow CSV exports.")
    model, _, _ = CONFIG[kind]
    fields = [f.name for f in model._meta.fields if f.name not in {"created_at", "updated_at"}]
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = f'attachment; filename="{kind}.csv"'
    writer = csv.writer(response); writer.writerow(fields)
    for obj in _scope_org(model.objects.all(), request): writer.writerow([getattr(obj, f) for f in fields])
    return response

import csv as _csv
from django.http import HttpResponse, JsonResponse as _HttpResponse
from django.contrib import messages as _messages
from django.shortcuts import render as _render, redirect as _redirect
from .batch_import import IMPORTABLE_KINDS, SAMPLE_HEADERS, SAMPLE_ROWS, process_csv_upload

@login_required
def batch_sample_csv(request, kind):
    if kind == "inspection":
        resp = _HttpResponse(content_type="text/csv")
        resp["Content-Disposition"] = 'attachment; filename="inspection_sample.csv"'
        writer = _csv.writer(resp)
        writer.writerow(["Drivers' Name", "Registration Number", "Current Odometer Reading(KM)", "General Comment"])
        return resp
    if kind not in IMPORTABLE_KINDS:
        return _redirect("module_list", kind=kind)
    resp = _HttpResponse(content_type="text/csv")
    resp["Content-Disposition"] = f'attachment; filename="{kind}_sample.csv"'
    writer = _csv.writer(resp)
    writer.writerow(SAMPLE_HEADERS[kind])
    for r in SAMPLE_ROWS[kind]:
        writer.writerow(r)
    return resp

@login_required
@require_http_methods(["GET", "POST"])
def batch_upload(request, kind):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_import_export")):
        raise PermissionDenied("Your role does not allow CSV imports.")
    if kind == "inspection":
        error = None
        if request.method == "POST":
            f = request.FILES.get("csv_file")
            try:
                cnt = import_inspection_csv(f, org)
                _messages.success(request, f"Imported {cnt} inspection(s) and auto-logged defects.")
                return _redirect("module_list", kind="inspection")
            except Exception as exc:
                error = str(exc)
        return _render(request, "fleet/batch_upload.html", {"kind": "inspection", "title": "Inspections (DVIR)", "headers": ["Drivers' Name", "Registration Number", "Current Odometer Reading(KM)", "...14 checklist columns..."], "error": error})
    if kind not in IMPORTABLE_KINDS:
        return _redirect("module_list", kind=kind)
    error = None
    if request.method == "POST":
        f = request.FILES.get("csv_file")
        if not f:
            error = "Please choose a CSV file."
        else:
            try:
                count = process_csv_upload(kind, f, request.user, org)
                _messages.success(request, f"Successfully imported {count} {kind} record(s).")
                return _redirect("module_list", kind=kind)
            except Exception as exc:
                error = str(exc)
    return _render(request, "fleet/batch_upload.html", {
        "kind": kind,
        "title": kind.capitalize(),
        "headers": SAMPLE_HEADERS[kind],
        "error": error,
    })


from django.db import transaction as _tx
from .inspection_import import import_inspection_csv

@login_required
@_tx.atomic
def inspection_create(request):
    org, blocked = _require_active_org_for_write(request, "inspection")
    if blocked:
        return blocked
    _check_module_access(request, "inspection")
    selected_type = (request.POST.get("inspection_type") or request.GET.get("type") or "PreTrip").strip()
    if selected_type not in {"PreTrip", "PreMobilisation", "Technical"}:
        selected_type = "PreTrip"

    tpl = InspectionTemplate.objects.filter(inspection_type=selected_type, is_published=True).order_by("-version").first()
    if not tpl:
        vt, _ = VehicleType.objects.get_or_create(name="Light Vehicle")
        names = {"PreTrip": "Pre-Trip Checklist", "PreMobilisation": "Pre-Mobilisation Checklist", "Technical": "Technical Checklist"}
        tpl = InspectionTemplate.objects.create(inspection_type=selected_type, vehicle_type=vt, name=names[selected_type], version=1, is_published=True)

    items = list(tpl.items.all())

    if request.method == "POST":
        vehicle = get_object_or_404(_scope_org(Vehicle.objects.all(), request), pk=request.POST.get("vehicle"))
        driver = get_object_or_404(_scope_org(Driver.objects.all(), request), pk=request.POST.get("driver"))
        odo_raw = (request.POST.get("odometer_km") or "").strip()

        extra_labels = request.POST.getlist("custom_label[]")
        extra_sevs = request.POST.getlist("custom_severity[]")
        extra_res = request.POST.getlist("custom_result[]")
        extra_cmts = request.POST.getlist("custom_comment[]")

        custom_entries = []
        next_order = max([i.display_order for i in items], default=0) + 1
        for i, raw_lbl in enumerate(extra_labels):
            lbl = (raw_lbl or "").strip()
            if not lbl:
                continue
            sev = extra_sevs[i] if i < len(extra_sevs) and extra_sevs[i] in {"Minor", "Major", "Critical"} else "Major"
            res = extra_res[i] if i < len(extra_res) and extra_res[i] in {"Pass", "Fail", "NA"} else "Pass"
            cmt = (extra_cmts[i] if i < len(extra_cmts) else "").strip()
            if res == "Fail" and not cmt:
                messages.error(request, f"Comment required for failed custom item: {lbl}")
                return render(request, "fleet/inspection_form.html", {
                    "title": "New Vehicle Inspection", "template": tpl, "items": items, "selected_type": selected_type,
                    "vehicles": _scope_org(Vehicle.objects.all(), request), "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
                })
            ni = InspectionItem.objects.create(template=tpl, label=lbl[:200], severity_on_fail=sev, is_required=False, display_order=next_order)
            next_order += 1
            custom_entries.append((ni, res, cmt))

        for item in items:
            if request.POST.get(f"res_{item.pk}") == "Fail" and not (request.POST.get(f"cmt_{item.pk}") or "").strip():
                messages.error(request, f"Comment required for failed item #{item.display_order}: {item.label}")
                return render(request, "fleet/inspection_form.html", {
                    "title": "New Vehicle Inspection", "template": tpl, "items": items, "selected_type": selected_type,
                    "vehicles": _scope_org(Vehicle.objects.all(), request), "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
                })

        meter = None
        if odo_raw:
            odo_val = Decimal(odo_raw)
            meter = MeterReading.objects.create(vehicle=vehicle, reading_type="Odometer", reading=odo_val, source_type="Inspection", is_confirmed=True)
            if not vehicle.current_odometer_km or odo_val > vehicle.current_odometer_km:
                vehicle.current_odometer_km = odo_val
                vehicle.save(update_fields=["current_odometer_km", "updated_at"])

        insp = Inspection.objects.create(vehicle=vehicle, template=tpl, driver=driver, inspection_type=selected_type, status="Submitted", meter_reading=meter)
        defects_logged = 0
        for item, res, cmt in [(it, request.POST.get(f"res_{it.pk}", "Pass"), (request.POST.get(f"cmt_{it.pk}") or "").strip()) for it in items] + custom_entries:
            ir = InspectionResult.objects.create(inspection=insp, item=item, result=res, comment=cmt)
            if res == "Fail":
                Defect.objects.create(vehicle=vehicle, inspection_result=ir, severity=item.severity_on_fail, description=f"[{item.label}] {cmt}")
                defects_logged += 1

        record_audit(request, insp, "CREATE", {}, {"inspection_type": selected_type, "vehicle": str(vehicle), "defects": defects_logged})
        messages.success(request, f"{tpl.get_inspection_type_display()} saved for {vehicle}. {defects_logged} defect(s) auto-logged.")
        return redirect("module_list", kind="inspection")

    return render(request, "fleet/inspection_form.html", {
        "title": "New Vehicle Inspection",
        "template": tpl,
        "items": items,
        "selected_type": selected_type,
        "vehicles": _scope_org(Vehicle.objects.all(), request),
        "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
    })

@login_required
def journey_edit(request, pk=None):
    org, blocked = _require_active_org_for_write(request, "journey")
    if blocked:
        return blocked
    _check_module_access(request, "journey")
    qs = _scope_org(JourneyPlan.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk) if pk else None

    q_defs = [
        ("q_rested_fit", "Have you had at least 7 hours of rest in the last 24 hours and feel fit to drive?"),
        ("q_no_alcohol_meds", "Are you completely free from alcohol, drugs, or drowsy medication?"),
        ("q_permit_valid", "Are you carrying a valid driving permit for this vehicle class?"),
        ("q_pretrip_done", "Have you completed a pre-trip vehicle inspection with zero critical defects?"),
        ("q_seatbelts_cargo", "Are all seatbelts functional and is cargo/luggage properly secured?"),
        ("q_route_weather_briefed", "Have you been briefed on route blackspots, speed limits, and weather conditions?"),
        ("q_ivms_comms_working", "Are IVMS tracking, panic button, and communication devices active and charged?"),
        ("q_no_unauthorized_passengers", "Do you commit to zero unauthorized passengers and zero mobile phone use while driving?"),
    ]

    if request.method == "POST":
        vehicle = get_object_or_404(_scope_org(Vehicle.objects.all(), request), pk=request.POST.get("vehicle"))
        driver = get_object_or_404(_scope_org(Driver.objects.all(), request), pk=request.POST.get("driver"))
        if not obj:
            obj = JourneyPlan(organization=org)

        obj.vehicle = vehicle
        obj.driver = driver
        obj.origin = (request.POST.get("origin") or "").strip()
        obj.destination = (request.POST.get("destination") or "").strip()
        obj.waypoints = (request.POST.get("waypoints") or "").strip()
        obj.purpose = (request.POST.get("purpose") or "").strip()
        obj.planned_departure = request.POST.get("planned_departure")
        obj.estimated_arrival = request.POST.get("estimated_arrival")
        obj.passenger_count = int(request.POST.get("passenger_count") or 0)
        obj.risk_level = request.POST.get("risk_level", "Low")
        obj.status = request.POST.get("status", "Submitted")
        obj.driver_declaration_notes = (request.POST.get("driver_declaration_notes") or "").strip()

        all_passed = True
        for field_name, _ in q_defs:
            val = request.POST.get(field_name) == "yes"
            setattr(obj, field_name, val)
            if not val:
                all_passed = False

        if not all_passed:
            obj.risk_level = "High"
            if obj.status in {"Approved", "InTransit"}:
                obj.status = "Rejected"
            messages.warning(request, "One or more road safety checks failed — journey placed on Safety Hold (High Risk).")
        else:
            if obj.status == "Approved" and not obj.approved_by_id:
                obj.approved_by = request.user
            messages.success(request, f"Journey Plan saved ({obj.safety_score}/8 road safety checks passed).")

        obj.save()
        record_audit(request, obj, "UPDATE" if pk else "CREATE", {}, {"journey_no": obj.journey_no, "status": obj.status})
        return redirect("module_list", kind="journey")

    safety_questions = [(fname, label, getattr(obj, fname) if obj else True) for fname, label in q_defs]
    return render(request, "fleet/journey_form.html", {
        "title": f"Edit Journey {obj.journey_no}" if obj else "New Journey Management Plan",
        "obj": obj,
        "vehicles": _scope_org(Vehicle.objects.all(), request),
        "drivers": _scope_org(Driver.objects.filter(status="Active"), request),
        "safety_questions": safety_questions,
    })

from django.db.models import ProtectedError as _ProtectedError
from .status_flow import log_status_change, get_progress_context

@login_required
def module_detail(request, kind, pk):
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk)

    skip = {"id", "organization", "created_at", "updated_at"}
    fields = []
    for f in model._meta.fields:
        if f.name in skip:
            continue
        label = f.verbose_name.capitalize()
        disp_fn = getattr(obj, f"get_{f.name}_display", None)
        val = disp_fn() if callable(disp_fn) else getattr(obj, f.name)
        if isinstance(val, Decimal):
            val = f"{val:,.1f}"
        fields.append((label, val))
    fields.append(("Created At", obj.created_at.strftime("%Y-%m-%d %H:%M")))
    fields.append(("Last Updated", obj.updated_at.strftime("%Y-%m-%d %H:%M")))

    inspection_results = obj.results.select_related("item").order_by("item__display_order") if kind == "inspection" else None
    safety_checks = None
    if kind == "journey":
        safety_checks = [
            ("Had at least 7 hours of rest in the last 24h and fit to drive?", obj.q_rested_fit),
            ("Free from alcohol, drugs, or drowsy medication?", obj.q_no_alcohol_meds),
            ("Carrying valid driving permit for this vehicle class?", obj.q_permit_valid),
            ("Completed pre-trip inspection with zero critical defects?", obj.q_pretrip_done),
            ("All seatbelts functional and cargo properly secured?", obj.q_seatbelts_cargo),
            ("Briefed on route blackspots, speed limits, and weather?", obj.q_route_weather_briefed),
            ("IVMS tracking, panic button, and comms active and charged?", obj.q_ivms_comms_working),
            ("Committed to zero unauthorized passengers and zero phone use?", obj.q_no_unauthorized_passengers),
        ]

    return render(request, "fleet/detail.html", {
        "title": f"{title[:-1]} Details",
        "kind": kind,
        "obj": obj,
        "is_editable": getattr(obj, "editable", True),
        "fields": fields,
        "inspection_results": inspection_results,
        "safety_checks": safety_checks,
        "driver_certs": obj.certificates.all() if kind == "driver" else None,
        "vehicle_certs": obj.certificates.all() if kind == "vehicle" else None,
        "audit_logs": AuditLog.objects.filter(entity_type=model.__name__, entity_id=_to_uuid_or_namespace(obj.pk)).select_related("actor_user").order_by("-occurred_at")[:25],
        **get_progress_context(kind, obj),
    })


@login_required
@require_http_methods(["POST"])
def advance_status(request, kind, pk):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    if kind not in {"workorder", "order"}:
        raise PermissionDenied
    _check_module_access(request, kind)
    model, _, title = CONFIG[kind]
    obj = get_object_or_404(_scope_org(model.objects.all(), request), pk=pk)
    new_st = (request.POST.get("to_status") or "").strip()
    note = (request.POST.get("status_note") or "").strip()

    if new_st == "Draft" and obj.status != "Draft":
        messages.error(request, "Submitted records cannot be reverted back to Draft status.")
        return redirect("module_detail", kind=kind, pk=pk)

    transitions = {
        "workorder": {"Draft":{"Open","Cancelled"},"Open":{"InProgress","Cancelled"},"InProgress":{"PendingApproval","Cancelled"},"PendingApproval":{"Completed","InProgress","Cancelled"},"Completed":{"Verified"},"Verified":set(),"Cancelled":set()},
        "order": {"Draft":{"Confirmed","Cancelled"},"Confirmed":{"Dispatched","Cancelled"},"Dispatched":{"Delivered","Cancelled"},"Delivered":{"Invoiced"},"Invoiced":set(),"Cancelled":set()},
    }
    valid_statuses = {value for value, _label in model.STATUS}
    if new_st not in valid_statuses or new_st not in transitions[kind].get(obj.status, set()):
        messages.error(request, f"Transition from {obj.status} to {new_st or 'blank'} is not allowed.")
        return redirect("module_detail", kind=kind, pk=pk)
    approval_targets = {"workorder":{"Completed","Verified"},"order":{"Delivered","Invoiced"}}
    perms = getattr(request, "perms", {})
    if new_st in approval_targets[kind] and not (request.user.is_superuser or request.user.is_staff or perms.get("can_approve")):
        raise PermissionDenied("Your role does not allow approving this transition.")
    if new_st in valid_statuses:
        old_st = obj.status
        obj.status = new_st
        if kind == "workorder" and new_st == "Completed" and not obj.completed_at:
            obj.completed_at = timezone.now()
        elif kind == "workorder" and new_st == "Verified" and not obj.verified_at:
            obj.verified_at = timezone.now()
        obj.save()
        log_status_change(getattr(request, "org", None), kind, obj, old_st, new_st, request.user, note)
        record_audit(request, obj, "STATUS_CHANGE", {"status": old_st}, {"status": new_st, "note": note})
        messages.success(request, f"{title[:-1]} status updated: {old_st} → {new_st}")
    return redirect("module_detail", kind=kind, pk=pk)


@login_required
@require_http_methods(["GET", "POST"])
def module_delete(request, kind, pk):
    org, blocked = _require_active_org_for_write(request, kind)
    if blocked:
        return blocked
    if kind not in CONFIG:
        raise PermissionDenied
    _check_module_access(request, kind)
    perms = getattr(request, "perms", {})
    if not (request.user.is_superuser or request.user.is_staff or perms.get("can_approve")):
        raise PermissionDenied("Only administrators or authorized approvers can delete records.")

    model, _, title = CONFIG[kind]
    qs = _scope_org(model.objects.all(), request)
    obj = get_object_or_404(qs, pk=pk)

    if hasattr(obj, "editable") and not obj.editable:
        messages.error(request, "Finalized records are locked and cannot be deleted.")
        return redirect("module_detail", kind=kind, pk=pk)

    if request.method == "POST":
        label = str(obj)
        try:
            snap = _serialize_instance(obj)
            record_audit(request, obj, "DELETE", snap, {})
            obj.delete()
            messages.success(request, f"Deleted {title[:-1]}: {label}")
            return redirect("module_list", kind=kind)
        except _ProtectedError:
            messages.error(request, f"Cannot delete '{label}' because it has linked operational records.")
            return redirect("module_detail", kind=kind, pk=pk)

    return render(request, "fleet/confirm_delete.html", {
        "title": f"Delete {title[:-1]}",
        "singular_title": title[:-1],
        "kind": kind,
        "obj": obj,
    })

```

### `fleet/management/__init__.py`
```python

```

### `fleet/management/commands/__init__.py`
```python

```

### `fleet/management/commands/seed_apexfleet_demo.py`
```python
from decimal import Decimal
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone
from fleet.models import Organization, Location, Department, VehicleType, Driver, Vehicle, Vendor, InventoryItem, FuelStation, FuelTransaction, WorkOrder, MaintenancePlan
from release3.models import Tyre, PurchaseRequest
from release4.models import Workshop, ServiceBay, TechnicianProfile, CostCentre, FleetBudget

ORG_NAME="ApexFleet Demo"
COUNT=50

class Command(BaseCommand):
    help="Create or remove an isolated ApexFleet Demo tenant with 50 linked records per supported operational model."
    def add_arguments(self, parser):
        parser.add_argument("--count",type=int,default=COUNT)
        parser.add_argument("--cleanup",action="store_true")
    @transaction.atomic
    def handle(self,*args,**opts):
        if opts["cleanup"]:
            org=Organization.objects.filter(name=ORG_NAME).first()
            if not org:
                self.stdout.write("ApexFleet Demo does not exist."); return
            # Deliberately require cascading through the application schema rather than risking partial live deletion.
            raise CommandError("Cleanup is protected because many models use PROTECT. Restore the pre-seed database dump to remove the complete demo tenant safely.")
        n=max(1,min(opts["count"],500))
        org,_=Organization.objects.get_or_create(name=ORG_NAME,defaults={"timezone":"Africa/Kampala"})
        vtype,_=VehicleType.objects.get_or_create(name="Demo Light Commercial")
        User=get_user_model(); users=[]
        locations=[]; departments=[]
        for i in range(1,n+1):
            loc,_=Location.objects.get_or_create(organization=org,code=f"DLOC{i:03d}",defaults={"name":f"Demo Location {i:03d}"}); locations.append(loc)
            dep,_=Department.objects.get_or_create(organization=org,name=f"Demo Department {i:03d}"); departments.append(dep)
            username=f"demo.tech{i:03d}"
            user,_=User.objects.get_or_create(username=username,defaults={"first_name":"Demo","last_name":f"Technician {i:03d}","email":f"{username}@example.invalid","is_active":True})
            if not user.has_usable_password(): pass
            else: user.set_unusable_password(); user.save(update_fields=["password"])
            users.append(user)
            TechnicianProfile.objects.get_or_create(organization=org,employee_no=f"DTECH{i:03d}",defaults={"user":user,"primary_skill":["General","Electrical","Tyre","Body","Inspection"][(i-1)%5],"hourly_rate":Decimal(25000+i*100),"active":True})
        vehicles=[]; drivers=[]; vendors=[]; items=[]; workshops=[]; workorders=[]
        for i in range(1,n+1):
            driver,_=Driver.objects.get_or_create(organization=org,employee_no=f"DDRV{i:03d}",defaults={"full_name":f"Demo Driver {i:03d}","status":"Active","licence_no":f"DEMO-LIC-{i:05d}","licence_classes":"B,CM","licence_expiry":timezone.localdate()+timezone.timedelta(days=180+i)}); drivers.append(driver)
            vehicle,_=Vehicle.objects.get_or_create(organization=org,registration_no=f"DML{i:03d}X",defaults={"vin":f"DEMOUGVIN{i:010d}","vehicle_type":vtype,"location":locations[(i-1)%n],"department":departments[(i-1)%n],"make":["Toyota","Isuzu","Mitsubishi","Ford"][(i-1)%4],"model":["Hilux","D-Max","Canter","Ranger"][(i-1)%4],"model_year":2020+(i%6),"status":"Active","current_odometer_km":Decimal(10000+i*750)}); vehicles.append(vehicle)
            vendor,_=Vendor.objects.get_or_create(organization=org,name=f"Demo Vendor {i:03d}",defaults={"status":"Active"}); vendors.append(vendor)
            item,_=InventoryItem.objects.get_or_create(organization=org,item_code=f"DITEM{i:04d}",defaults={"description":f"Demo Fleet Part {i:03d}","unit_of_measure":"Each","reorder_level":Decimal(5+i%8),"standard_cost":Decimal(15000+i*1250)}); items.append(item)
            FuelStation.objects.get_or_create(organization=org,name=f"Demo Fuel Station {i:03d}",defaults={"location":f"Kampala Demo Zone {i:03d}"})
            workshop,_=Workshop.objects.get_or_create(organization=org,code=f"DWS{i:03d}",defaults={"name":f"Demo Workshop {i:03d}","location":locations[(i-1)%n],"active":True}); workshops.append(workshop)
            ServiceBay.objects.get_or_create(workshop=workshop,code=f"BAY{i:03d}",defaults={"bay_type":["General","Heavy","Inspection","Tyre","Wash"][(i-1)%5],"capacity_tonnes":Decimal(3+(i%10)),"active":True})
            cc,_=CostCentre.objects.get_or_create(organization=org,code=f"DCC{i:03d}",defaults={"name":f"Demo Cost Centre {i:03d}","department":departments[(i-1)%n],"active":True})
            FleetBudget.objects.get_or_create(cost_centre=cc,fiscal_year=timezone.localdate().year,category=["Maintenance","Fuel","Tyres","Procurement","Compliance"][(i-1)%5],defaults={"organization":org,"amount":Decimal(5000000+i*100000)})
            Tyre.objects.get_or_create(organization=org,serial_no=f"DTYRE{i:05d}",defaults={"manufacturer":["Michelin","Bridgestone","Apollo","Goodyear"][(i-1)%4],"pattern":"Demo All Terrain","size":"265/65R17","purchase_date":timezone.localdate()-timezone.timedelta(days=i),"purchase_cost":Decimal(450000+i*2500),"status":"InStock","current_tread_mm":Decimal("12.0")})
        for i in range(1,n+1):
            wo=WorkOrder(organization=org,vehicle=vehicles[(i-1)%n],origin_type="Manual",status=["Draft","Open","InProgress"][(i-1)%3],description=f"DEMO work order {i:03d}: scheduled inspection and maintenance",assigned_user=users[(i-1)%n],vendor=vendors[(i-1)%n],currency="UGX",estimated_cost=Decimal(200000+i*10000),requested_by=users[0]); wo.save(); workorders.append(wo)
            MaintenancePlan.objects.get_or_create(vehicle=vehicles[(i-1)%n],name=f"Demo Service Plan {i:03d}",defaults={"interval_days":90,"interval_km":Decimal(5000),"lead_days":14,"lead_km":Decimal(500)})
            PurchaseRequest.objects.get_or_create(organization=org,request_no=f"DPR-{i:05d}",defaults={"requested_by":users[(i-1)%n],"required_by":timezone.localdate()+timezone.timedelta(days=7+i%20),"status":"Draft","justification":f"Demo procurement requirement {i:03d}","work_order":workorders[(i-1)%n]})
            station=FuelStation.objects.filter(organization=org).order_by("name")[i-1]
            FuelTransaction.objects.get_or_create(organization=org,external_ref=f"DEMO-FUEL-{i:05d}",defaults={"vehicle":vehicles[(i-1)%n],"driver":drivers[(i-1)%n],"station":station,"transaction_at":timezone.now()-timezone.timedelta(days=i%30),"fuel_type":"Diesel","litres":Decimal(40+i%20),"unit_price":Decimal(5200),"total_cost":Decimal((40+i%20)*5200),"odometer_km":vehicles[(i-1)%n].current_odometer_km,"validation_status":"Confirmed"})
        summary={"locations":Location.objects.filter(organization=org).count(),"departments":Department.objects.filter(organization=org).count(),"drivers":Driver.objects.filter(organization=org).count(),"vehicles":Vehicle.objects.filter(organization=org).count(),"technicians":TechnicianProfile.objects.filter(organization=org).count(),"vendors":Vendor.objects.filter(organization=org).count(),"items":InventoryItem.objects.filter(organization=org).count(),"fuel_transactions":FuelTransaction.objects.filter(organization=org).count(),"work_orders":WorkOrder.objects.filter(organization=org).count(),"tyres":Tyre.objects.filter(organization=org).count(),"purchase_requests":PurchaseRequest.objects.filter(organization=org).count(),"workshops":Workshop.objects.filter(organization=org).count(),"service_bays":ServiceBay.objects.filter(workshop__organization=org).count(),"cost_centres":CostCentre.objects.filter(organization=org).count(),"budgets":FleetBudget.objects.filter(organization=org).count()}
        self.stdout.write(self.style.SUCCESS(f"Seeded {ORG_NAME}: {summary}"))

```

### `fleet/migrations/0001_initial.py`
```python
# Generated by Django 5.2.19 on 2026-11-16 13:21

import django.core.validators
import django.db.models.deletion
import django.utils.timezone
import uuid
from decimal import Decimal
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='BackupRun',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('started_at', models.DateTimeField()),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('status', models.CharField(choices=[('Started', 'Started'), ('Succeeded', 'Succeeded'), ('Failed', 'Failed')], max_length=20)),
                ('file_path', models.CharField(max_length=500)),
                ('size_bytes', models.PositiveBigIntegerField(default=0)),
                ('restore_tested_at', models.DateTimeField(blank=True, null=True)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Driver',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('employee_no', models.CharField(max_length=40)),
                ('full_name', models.CharField(max_length=150)),
                ('status', models.CharField(choices=[('Active', 'Active'), ('Suspended', 'Suspended'), ('Inactive', 'Inactive')], default='Active', max_length=20)),
                ('licence_no', models.CharField(max_length=60, unique=True)),
                ('licence_classes', models.CharField(blank=True, max_length=80)),
                ('licence_expiry', models.DateField()),
            ],
        ),
        migrations.CreateModel(
            name='FuelCard',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('card_no_masked', models.CharField(max_length=30, unique=True)),
                ('status', models.CharField(default='Active', max_length=20)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='FuelStation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=120)),
                ('location', models.CharField(blank=True, max_length=180)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='InspectionItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('label', models.CharField(max_length=200)),
                ('severity_on_fail', models.CharField(choices=[('Minor', 'Minor'), ('Major', 'Major'), ('Critical', 'Critical')], max_length=20)),
                ('is_required', models.BooleanField(default=True)),
                ('display_order', models.PositiveIntegerField()),
            ],
            options={
                'ordering': ['display_order'],
            },
        ),
        migrations.CreateModel(
            name='InspectionTemplate',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=120)),
                ('version', models.PositiveIntegerField(default=1)),
                ('is_published', models.BooleanField(default=False)),
            ],
        ),
        migrations.CreateModel(
            name='MaintenancePlan',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=120)),
                ('interval_days', models.PositiveIntegerField(blank=True, null=True)),
                ('interval_km', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('interval_hours', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('lead_days', models.PositiveIntegerField(default=30)),
                ('lead_km', models.DecimalField(decimal_places=1, default=500, max_digits=12, validators=[django.core.validators.MinValueValidator(0)])),
                ('last_service_date', models.DateField(blank=True, null=True)),
                ('last_service_km', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='MeterReading',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('reading_type', models.CharField(choices=[('Odometer', 'Odometer'), ('EngineHours', 'Engine hours')], max_length=20)),
                ('reading', models.DecimalField(decimal_places=1, max_digits=12, validators=[django.core.validators.MinValueValidator(0)])),
                ('recorded_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('source_type', models.CharField(default='Manual', max_length=30)),
                ('source_id', models.UUIDField(blank=True, null=True)),
                ('is_confirmed', models.BooleanField(default=False)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Organization',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=150, unique=True)),
                ('timezone', models.CharField(default='Africa/Kampala', max_length=50)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='VehicleType',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=80, unique=True)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='FuelImportBatch',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('source_file', models.FileField(upload_to='fuel_imports/%Y/%m/')),
                ('status', models.CharField(default='Pending', max_length=20)),
                ('row_count', models.PositiveIntegerField(default=0)),
                ('error_count', models.PositiveIntegerField(default=0)),
                ('reversed_at', models.DateTimeField(blank=True, null=True)),
                ('imported_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='FuelTransaction',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('external_ref', models.CharField(blank=True, max_length=100, null=True)),
                ('transaction_at', models.DateTimeField()),
                ('fuel_type', models.CharField(max_length=20)),
                ('litres', models.DecimalField(decimal_places=3, max_digits=12, validators=[django.core.validators.MinValueValidator(Decimal('0.001'))])),
                ('unit_price', models.DecimalField(decimal_places=4, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('total_cost', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('odometer_km', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('validation_status', models.CharField(choices=[('Pending', 'Pending'), ('Confirmed', 'Confirmed'), ('Exception', 'Exception')], default='Pending', max_length=20)),
                ('driver', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.driver')),
                ('fuel_card', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.fuelcard')),
                ('import_batch', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.fuelimportbatch')),
                ('station', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.fuelstation')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='FuelException',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('rule_code', models.CharField(max_length=40)),
                ('status', models.CharField(choices=[('Open', 'Open'), ('Resolved', 'Resolved'), ('Dismissed', 'Dismissed')], default='Open', max_length=20)),
                ('resolution_note', models.TextField(blank=True)),
                ('fuel_transaction', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='exceptions', to='fleet.fueltransaction')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Inspection',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('inspection_type', models.CharField(choices=[('PreTrip', 'Pre-trip'), ('PostTrip', 'Post-trip'), ('Other', 'Other')], max_length=20)),
                ('performed_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Submitted', 'Submitted'), ('Reviewed', 'Reviewed')], default='Draft', max_length=20)),
                ('driver', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.driver')),
                ('template', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.inspectiontemplate')),
                ('meter_reading', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.meterreading')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='InspectionResult',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('result', models.CharField(choices=[('Pass', 'Pass'), ('Fail', 'Fail'), ('NA', 'Not applicable')], max_length=10)),
                ('comment', models.TextField(blank=True)),
                ('inspection', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='results', to='fleet.inspection')),
                ('item', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.inspectionitem')),
            ],
        ),
        migrations.AddField(
            model_name='inspectionitem',
            name='template',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='items', to='fleet.inspectiontemplate'),
        ),
        migrations.CreateModel(
            name='Notification',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('type', models.CharField(max_length=40)),
                ('payload', models.JSONField(default=dict)),
                ('status', models.CharField(choices=[('Pending', 'Pending'), ('Sent', 'Sent'), ('Read', 'Read'), ('Failed', 'Failed')], default='Pending', max_length=20)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Location',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('code', models.CharField(max_length=30)),
                ('name', models.CharField(max_length=120)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='locations', to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='InventoryItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('item_code', models.CharField(max_length=50)),
                ('description', models.CharField(max_length=200)),
                ('unit_of_measure', models.CharField(max_length=20)),
                ('reorder_level', models.DecimalField(decimal_places=2, default=0, max_digits=12, validators=[django.core.validators.MinValueValidator(0)])),
                ('standard_cost', models.DecimalField(decimal_places=2, default=0, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
        ),
        migrations.AddField(
            model_name='fuelstation',
            name='organization',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization'),
        ),
        migrations.AddField(
            model_name='driver',
            name='organization',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization'),
        ),
        migrations.CreateModel(
            name='Department',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=100)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='AuditLog',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('entity_type', models.CharField(max_length=80)),
                ('entity_id', models.UUIDField(blank=True, null=True)),
                ('action', models.CharField(max_length=40)),
                ('old_values', models.JSONField(blank=True, null=True)),
                ('new_values', models.JSONField(blank=True, null=True)),
                ('occurred_at', models.DateTimeField(default=django.utils.timezone.now, editable=False)),
                ('actor_user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'ordering': ['-occurred_at'],
            },
        ),
        migrations.CreateModel(
            name='Attachment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('file', models.FileField(upload_to='attachments/%Y/%m/')),
                ('file_name', models.CharField(max_length=255)),
                ('content_type', models.CharField(max_length=100)),
                ('size_bytes', models.PositiveBigIntegerField()),
                ('uploaded_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='ApprovalRule',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('min_amount', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('required_group', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='auth.group')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='ServiceReminder',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('status', models.CharField(choices=[('DueSoon', 'Due soon'), ('Overdue', 'Overdue'), ('Completed', 'Completed')], max_length=20)),
                ('due_date', models.DateField(blank=True, null=True)),
                ('due_km', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True)),
                ('generated_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('maintenance_plan', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='reminders', to='fleet.maintenanceplan')),
            ],
        ),
        migrations.CreateModel(
            name='StockLocation',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=100)),
                ('location', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.location')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Vehicle',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('registration_no', models.CharField(blank=True, max_length=40, null=True)),
                ('vin', models.CharField(blank=True, max_length=40, null=True)),
                ('make', models.CharField(max_length=80)),
                ('model', models.CharField(max_length=80)),
                ('model_year', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('status', models.CharField(choices=[('Active', 'Active'), ('Unsafe', 'Unsafe'), ('Maintenance', 'Maintenance'), ('Disposed', 'Disposed')], default='Active', max_length=30)),
                ('current_odometer_km', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('current_engine_hours', models.DecimalField(blank=True, decimal_places=1, max_digits=12, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('department', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.department')),
                ('location', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.location')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('vehicle_type', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicletype')),
            ],
        ),
        migrations.AddField(
            model_name='meterreading',
            name='vehicle',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='meter_readings', to='fleet.vehicle'),
        ),
        migrations.AddField(
            model_name='maintenanceplan',
            name='vehicle',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='maintenance_plans', to='fleet.vehicle'),
        ),
        migrations.AddField(
            model_name='inspection',
            name='vehicle',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicle'),
        ),
        migrations.AddField(
            model_name='fueltransaction',
            name='vehicle',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicle'),
        ),
        migrations.AddField(
            model_name='fuelcard',
            name='vehicle',
            field=models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicle'),
        ),
        migrations.CreateModel(
            name='Defect',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('severity', models.CharField(choices=[('Minor', 'Minor'), ('Major', 'Major'), ('Critical', 'Critical')], max_length=20)),
                ('status', models.CharField(choices=[('Open', 'Open'), ('Planned', 'Planned'), ('Resolved', 'Resolved'), ('Verified', 'Verified')], default='Open', max_length=20)),
                ('description', models.TextField()),
                ('reported_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('inspection_result', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.inspectionresult')),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='defects', to='fleet.vehicle')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='VehicleAssignment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('start_at', models.DateTimeField()),
                ('end_at', models.DateTimeField(blank=True, null=True)),
                ('driver', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.driver')),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='assignments', to='fleet.vehicle')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='VehicleDocument',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('document_type', models.CharField(max_length=40)),
                ('expiry_date', models.DateField(blank=True, null=True)),
                ('attachment', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.attachment')),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='documents', to='fleet.vehicle')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.AddField(
            model_name='inspectiontemplate',
            name='vehicle_type',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicletype'),
        ),
        migrations.CreateModel(
            name='Vendor',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('name', models.CharField(max_length=150)),
                ('status', models.CharField(default='Active', max_length=20)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrder',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('work_order_no', models.CharField(editable=False, max_length=30)),
                ('origin_type', models.CharField(choices=[('Defect', 'Defect'), ('PM', 'Preventive maintenance'), ('Manual', 'Manual')], default='Manual', max_length=20)),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Open', 'Open'), ('InProgress', 'In progress'), ('PendingApproval', 'Pending approval'), ('Completed', 'Completed'), ('Verified', 'Verified'), ('Cancelled', 'Cancelled')], default='Draft', max_length=25)),
                ('description', models.TextField()),
                ('opened_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('verified_at', models.DateTimeField(blank=True, null=True)),
                ('currency', models.CharField(default='UGX', max_length=3)),
                ('estimated_cost', models.DecimalField(decimal_places=2, default=0, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('assigned_user', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('requested_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='requested_work_orders', to=settings.AUTH_USER_MODEL)),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='work_orders', to='fleet.vehicle')),
                ('vendor', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.vendor')),
            ],
        ),
        migrations.CreateModel(
            name='VehicleDowntime',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('started_at', models.DateTimeField()),
                ('ended_at', models.DateTimeField(blank=True, null=True)),
                ('reason', models.CharField(max_length=200)),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.vehicle')),
                ('work_order', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='StockMovement',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('movement_type', models.CharField(choices=[('Receipt', 'Receipt'), ('Issue', 'Issue'), ('Transfer', 'Transfer'), ('Return', 'Return'), ('Adjustment', 'Adjustment')], max_length=20)),
                ('quantity', models.DecimalField(decimal_places=2, max_digits=12)),
                ('unit_cost', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('occurred_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('note', models.CharField(blank=True, max_length=200)),
                ('item', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='movements', to='fleet.inventoryitem')),
                ('stock_location', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.stocklocation')),
                ('work_order', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrderApproval',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('decision', models.CharField(choices=[('Approved', 'Approved'), ('Rejected', 'Rejected')], max_length=15)),
                ('decided_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('note', models.TextField(blank=True)),
                ('approver', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='approvals', to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrderCost',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('cost_type', models.CharField(choices=[('External', 'External'), ('Miscellaneous', 'Miscellaneous')], max_length=20)),
                ('description', models.CharField(max_length=200)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='costs', to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrderLabour',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('hours', models.DecimalField(decimal_places=2, max_digits=8, validators=[django.core.validators.MinValueValidator(0)])),
                ('hourly_rate', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('technician', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='labour', to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrderPart',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('quantity', models.DecimalField(decimal_places=2, max_digits=12, validators=[django.core.validators.MinValueValidator(Decimal('0.01'))])),
                ('unit_cost', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('item', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.inventoryitem')),
                ('stock_movement', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, to='fleet.stockmovement')),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='parts', to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='WorkOrderTask',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('description', models.TextField()),
                ('status', models.CharField(default='Open', max_length=20)),
                ('defect', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.defect')),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tasks', to='fleet.workorder')),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.AddConstraint(
            model_name='inspectionresult',
            constraint=models.UniqueConstraint(fields=('inspection', 'item'), name='uq_inspection_result_item'),
        ),
        migrations.AddConstraint(
            model_name='location',
            constraint=models.UniqueConstraint(fields=('organization', 'code'), name='uq_location_org_code'),
        ),
        migrations.AddConstraint(
            model_name='inventoryitem',
            constraint=models.UniqueConstraint(fields=('organization', 'item_code'), name='uq_item_org_code'),
        ),
        migrations.AddConstraint(
            model_name='driver',
            constraint=models.UniqueConstraint(fields=('organization', 'employee_no'), name='uq_driver_org_employee'),
        ),
        migrations.AddConstraint(
            model_name='department',
            constraint=models.UniqueConstraint(fields=('organization', 'name'), name='uq_department_org_name'),
        ),
        migrations.AddConstraint(
            model_name='servicereminder',
            constraint=models.UniqueConstraint(condition=models.Q(('status__in', ['DueSoon', 'Overdue'])), fields=('maintenance_plan', 'status'), name='uq_active_service_reminder'),
        ),
        migrations.AddConstraint(
            model_name='fueltransaction',
            constraint=models.UniqueConstraint(condition=models.Q(('external_ref__isnull', False)), fields=('organization', 'external_ref'), name='uq_fuel_org_ref'),
        ),
        migrations.AddConstraint(
            model_name='vehicle',
            constraint=models.UniqueConstraint(condition=models.Q(('registration_no__isnull', False)), fields=('organization', 'registration_no'), name='uq_vehicle_org_reg'),
        ),
        migrations.AddConstraint(
            model_name='vehicle',
            constraint=models.UniqueConstraint(condition=models.Q(('vin__isnull', False)), fields=('organization', 'vin'), name='uq_vehicle_org_vin'),
        ),
        migrations.AddConstraint(
            model_name='inspectiontemplate',
            constraint=models.UniqueConstraint(fields=('vehicle_type', 'name', 'version'), name='uq_inspection_template_version'),
        ),
        migrations.AddConstraint(
            model_name='workorder',
            constraint=models.UniqueConstraint(fields=('organization', 'work_order_no'), name='uq_wo_org_no'),
        ),
    ]

```

### `fleet/migrations/0002_userprofile.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 06:44

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='UserProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('role', models.CharField(choices=[('TenantAdmin', 'Tenant Admin'), ('Manager', 'Fleet Manager'), ('Operator', 'Operator')], default='Operator', max_length=20)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='members', to='fleet.organization')),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='profile', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'abstract': False,
            },
        ),
    ]

```

### `fleet/migrations/0003_organizationmembership.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 06:55

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0002_userprofile'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='OrganizationMembership',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('role', models.CharField(choices=[('Admin', 'Tenant Admin'), ('Manager', 'Fleet Manager'), ('Operator', 'Operator')], default='Operator', max_length=20)),
                ('is_default', models.BooleanField(default=True)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='memberships', to='fleet.organization')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='org_memberships', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'constraints': [models.UniqueConstraint(fields=('user', 'organization'), name='uq_user_org_membership')],
            },
        ),
    ]

```

### `fleet/migrations/0004_journeyplan.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 07:54

import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0003_organizationmembership'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='JourneyPlan',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('journey_no', models.CharField(editable=False, max_length=30)),
                ('origin', models.CharField(max_length=120)),
                ('destination', models.CharField(max_length=120)),
                ('waypoints', models.CharField(blank=True, max_length=250)),
                ('purpose', models.CharField(max_length=200)),
                ('planned_departure', models.DateTimeField()),
                ('estimated_arrival', models.DateTimeField()),
                ('actual_arrival', models.DateTimeField(blank=True, null=True)),
                ('passenger_count', models.PositiveSmallIntegerField(default=0)),
                ('cargo_description', models.CharField(blank=True, max_length=200)),
                ('risk_level', models.CharField(choices=[('Low', 'Low Risk'), ('Medium', 'Medium Risk'), ('High', 'High Risk')], default='Low', max_length=15)),
                ('night_driving_approved', models.BooleanField(default=False)),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Submitted', 'Pending Approval'), ('Approved', 'Approved / Ready'), ('InTransit', 'In Transit'), ('Completed', 'Completed / Arrived'), ('Rejected', 'Rejected / Hold')], default='Submitted', max_length=20)),
                ('supervisor_notes', models.TextField(blank=True)),
                ('q_rested_fit', models.BooleanField(default=False, verbose_name='Had at least 7 hours of rest in the last 24h and fit to drive?')),
                ('q_no_alcohol_meds', models.BooleanField(default=False, verbose_name='Free from alcohol, drugs, or drowsy medication?')),
                ('q_permit_valid', models.BooleanField(default=False, verbose_name='Carrying valid driving permit for this vehicle class?')),
                ('q_pretrip_done', models.BooleanField(default=False, verbose_name='Completed vehicle pre-trip inspection with no critical defects?')),
                ('q_seatbelts_cargo', models.BooleanField(default=False, verbose_name='All seatbelts functional and cargo/luggage properly secured?')),
                ('q_route_weather_briefed', models.BooleanField(default=False, verbose_name='Briefed on route blackspots, speed limits, and weather conditions?')),
                ('q_ivms_comms_working', models.BooleanField(default=False, verbose_name='IVMS / panic button / phone communication active and charged?')),
                ('q_no_unauthorized_passengers', models.BooleanField(default=False, verbose_name='Committed to zero unauthorized passengers and zero phone use while driving?')),
                ('driver_declaration_notes', models.TextField(blank=True)),
                ('approved_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='approved_journeys', to=settings.AUTH_USER_MODEL)),
                ('driver', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='journeys', to='fleet.driver')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='journeys', to='fleet.vehicle')),
            ],
            options={
                'constraints': [models.UniqueConstraint(fields=('organization', 'journey_no'), name='uq_journey_org_no')],
            },
        ),
    ]

```

### `fleet/migrations/0005_organizationmembership_allowed_modules.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:00

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0004_journeyplan'),
    ]

    operations = [
        migrations.AddField(
            model_name='organizationmembership',
            name='allowed_modules',
            field=models.CharField(blank=True, default='all', help_text="Comma-separated module keys (e.g. vehicle,driver,inspection,defect,maintenance,workorder,journey,fuel,item,movement,reports) or 'all'", max_length=250),
        ),
    ]

```

### `fleet/migrations/0006_customer_transportorder_and_more.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:05

import django.core.validators
import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0005_organizationmembership_allowed_modules'),
    ]

    operations = [
        migrations.CreateModel(
            name='Customer',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('customer_code', models.CharField(max_length=30)),
                ('name', models.CharField(max_length=150)),
                ('contact_person', models.CharField(blank=True, max_length=120)),
                ('phone', models.CharField(blank=True, max_length=40)),
                ('email', models.EmailField(blank=True, max_length=254)),
                ('address', models.CharField(blank=True, max_length=250)),
                ('tax_id', models.CharField(blank=True, max_length=60, verbose_name='TIN / Tax ID')),
                ('payment_terms', models.CharField(blank=True, default='Net 30 Days', max_length=60)),
                ('status', models.CharField(choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active', max_length=20)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='TransportOrder',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('order_no', models.CharField(editable=False, max_length=30)),
                ('service_type', models.CharField(choices=[('Cargo', 'Cargo / Freight Haulage'), ('Passenger', 'Staff / Passenger Shuttle'), ('Dedicated', 'Dedicated Vehicle Hire'), ('Project', 'Site / Project Logistics')], default='Cargo', max_length=20)),
                ('reference_po', models.CharField(blank=True, max_length=80, verbose_name='Client PO / LPO Ref')),
                ('pickup_location', models.CharField(max_length=150)),
                ('dropoff_location', models.CharField(max_length=150)),
                ('cargo_details', models.TextField(blank=True, verbose_name='Cargo / Passenger Details')),
                ('weight_tonnes', models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('scheduled_pickup', models.DateTimeField()),
                ('scheduled_delivery', models.DateTimeField(blank=True, null=True)),
                ('currency', models.CharField(default='UGX', max_length=3)),
                ('quoted_amount', models.DecimalField(decimal_places=2, default=0, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Confirmed', 'Confirmed'), ('Dispatched', 'Dispatched'), ('Delivered', 'Delivered'), ('Invoiced', 'Invoiced'), ('Cancelled', 'Cancelled')], default='Confirmed', max_length=20)),
                ('notes', models.TextField(blank=True)),
                ('customer', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='orders', to='fleet.customer')),
                ('driver', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='orders', to='fleet.driver')),
                ('journey_plan', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='orders', to='fleet.journeyplan')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('vehicle', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='orders', to='fleet.vehicle')),
            ],
        ),
        migrations.AddConstraint(
            model_name='customer',
            constraint=models.UniqueConstraint(fields=('organization', 'customer_code'), name='uq_customer_org_code'),
        ),
        migrations.AddConstraint(
            model_name='transportorder',
            constraint=models.UniqueConstraint(fields=('organization', 'order_no'), name='uq_order_org_no'),
        ),
    ]

```

### `fleet/migrations/0007_navigationitem.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:15

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0006_customer_transportorder_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='NavigationItem',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('module_key', models.CharField(max_length=30, unique=True)),
                ('label', models.CharField(max_length=80)),
                ('url_path', models.CharField(max_length=120)),
                ('group', models.CharField(choices=[('assets', 'Fleet Assets'), ('safety', 'Safety & Maintenance'), ('operations', 'Operations'), ('cost', 'Cost & Inventory')], default='operations', max_length=20)),
                ('display_order', models.PositiveIntegerField(default=10)),
                ('is_active', models.BooleanField(default=True)),
            ],
            options={
                'ordering': ['group', 'display_order', 'label'],
            },
        ),
    ]

```

### `fleet/migrations/0008_organizationrole_organizationmembership_custom_role_and_more.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:24

import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0007_navigationitem'),
    ]

    operations = [
        migrations.CreateModel(
            name='OrganizationRole',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=80)),
                ('description', models.CharField(blank=True, max_length=200)),
                ('allowed_modules', models.CharField(blank=True, default='all', max_length=250)),
                ('can_create', models.BooleanField(default=True, verbose_name='Can Create Records')),
                ('can_edit', models.BooleanField(default=True, verbose_name='Can Edit Records')),
                ('can_approve', models.BooleanField(default=False, verbose_name='Can Approve Journeys & Work Orders')),
                ('can_import_export', models.BooleanField(default=True, verbose_name='Can Upload & Export CSV')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='roles', to='fleet.organization')),
            ],
        ),
        migrations.AddField(
            model_name='organizationmembership',
            name='custom_role',
            field=models.ForeignKey(blank=True, help_text='Optional custom role overriding default module & action permissions', null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='members', to='fleet.organizationrole'),
        ),
        migrations.AddConstraint(
            model_name='organizationrole',
            constraint=models.UniqueConstraint(fields=('organization', 'name'), name='uq_org_role_name'),
        ),
    ]

```

### `fleet/migrations/0009_statushistory.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:37

import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0008_organizationrole_organizationmembership_custom_role_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='StatusHistory',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('entity_type', models.CharField(choices=[('workorder', 'Work Order'), ('order', 'Customer Order')], max_length=20)),
                ('entity_id', models.CharField(db_index=True, max_length=64)),
                ('reference_no', models.CharField(blank=True, max_length=50)),
                ('from_status', models.CharField(blank=True, max_length=30)),
                ('to_status', models.CharField(max_length=30)),
                ('note', models.CharField(blank=True, max_length=250)),
                ('changed_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]

```

### `fleet/migrations/0010_alter_fuelexception_fuel_transaction_and_more.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 08:48

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0009_statushistory'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.AlterField(
            model_name='fuelexception',
            name='fuel_transaction',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='exceptions', to='fleet.fueltransaction'),
        ),
        migrations.AlterField(
            model_name='notification',
            name='user',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL),
        ),
        migrations.AlterField(
            model_name='organizationmembership',
            name='organization',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='memberships', to='fleet.organization'),
        ),
        migrations.AlterField(
            model_name='organizationmembership',
            name='user',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='org_memberships', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AlterField(
            model_name='organizationrole',
            name='organization',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='roles', to='fleet.organization'),
        ),
        migrations.AlterField(
            model_name='userprofile',
            name='user',
            field=models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='profile', to=settings.AUTH_USER_MODEL),
        ),
        migrations.AlterField(
            model_name='workordercost',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='costs', to='fleet.workorder'),
        ),
        migrations.AlterField(
            model_name='workorderlabour',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='labour', to='fleet.workorder'),
        ),
        migrations.AlterField(
            model_name='workordertask',
            name='work_order',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='tasks', to='fleet.workorder'),
        ),
    ]

```

### `fleet/migrations/0011_savedreport.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 09:32

import django.db.models.deletion
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0010_alter_fuelexception_fuel_transaction_and_more'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='SavedReport',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('title', models.CharField(max_length=120)),
                ('report_type', models.CharField(max_length=40)),
                ('status_filter', models.CharField(blank=True, max_length=40)),
                ('date_from', models.DateField(blank=True, null=True)),
                ('date_to', models.DateField(blank=True, null=True)),
                ('created_by', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
            options={
                'ordering': ['-created_at'],
            },
        ),
    ]

```

### `fleet/migrations/0012_activeusersession.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 11:18

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0011_savedreport'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='ActiveUserSession',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('session_key', models.CharField(db_index=True, max_length=64)),
                ('browser_hash', models.CharField(max_length=64)),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='active_session', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'abstract': False,
            },
        ),
    ]

```

### `fleet/migrations/0013_inspectiontemplate_inspection_type_and_more.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 12:08

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0012_activeusersession'),
    ]

    operations = [
        migrations.AddField(
            model_name='inspectiontemplate',
            name='inspection_type',
            field=models.CharField(choices=[('PreTrip', 'Pre-Trip'), ('PreMobilisation', 'Pre-Mobilisation'), ('Technical', 'Technical Checklist')], default='PreTrip', max_length=25),
        ),
        migrations.AlterField(
            model_name='inspection',
            name='inspection_type',
            field=models.CharField(choices=[('PreTrip', 'Pre-Trip'), ('PreMobilisation', 'Pre-Mobilisation'), ('Technical', 'Technical Checklist')], max_length=20),
        ),
    ]

```

### `fleet/migrations/0014_drivercertificate.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 12:14

import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0013_inspectiontemplate_inspection_type_and_more'),
    ]

    operations = [
        migrations.CreateModel(
            name='DriverCertificate',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('certificate_type', models.CharField(choices=[('DrivingLicence', 'Driving Licence / Permit'), ('DefensiveDriving', 'Defensive Driving Certificate (DDC)'), ('MedicalFitness', 'Medical Fitness Certificate'), ('SiteInduction', 'Site / Client Safety Induction'), ('Hazmat', 'Hazardous Goods / Dangerous Cargo Permit'), ('FirstAid', 'First Aid & Fire Safety Certificate'), ('Other', 'Other Required Certificate')], max_length=30)),
                ('custom_title', models.CharField(blank=True, help_text="Specify title if 'Other' or additional details", max_length=120)),
                ('certificate_no', models.CharField(max_length=80)),
                ('issuing_authority', models.CharField(blank=True, max_length=120)),
                ('issued_date', models.DateField(blank=True, null=True)),
                ('expiry_date', models.DateField()),
                ('document_file', models.FileField(blank=True, null=True, upload_to='driver_certificates/%Y/%m/')),
                ('notes', models.CharField(blank=True, max_length=250)),
                ('driver', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='certificates', to='fleet.driver')),
            ],
            options={
                'ordering': ['expiry_date'],
            },
        ),
    ]

```

### `fleet/migrations/0015_vehiclecertificate.py`
```python
# Generated by Django 5.2.19 on 2026-11-17 12:41

import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0014_drivercertificate'),
    ]

    operations = [
        migrations.CreateModel(
            name='VehicleCertificate',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('certificate_type', models.CharField(choices=[('InsuranceComprehensive', 'Comprehensive Motor Insurance'), ('InsuranceThirdParty', 'Motor Third-Party (MTP) Insurance'), ('Roadworthiness', 'URA / MoWT Roadworthiness Sticker'), ('TechnicalInspection', 'Annual Technical Inspection Certificate'), ('GoodsInTransit', 'Goods-in-Transit / PSV / Commercial Permit'), ('FireExtinguisher', 'Fire Extinguisher & Safety Calibration'), ('Other', 'Other Required Vehicle Certificate')], max_length=35)),
                ('custom_title', models.CharField(blank=True, max_length=120)),
                ('certificate_no', models.CharField(max_length=80)),
                ('issuing_authority', models.CharField(blank=True, max_length=120)),
                ('issued_date', models.DateField(blank=True, null=True)),
                ('expiry_date', models.DateField()),
                ('document_file', models.FileField(blank=True, null=True, upload_to='vehicle_certificates/%Y/%m/')),
                ('notes', models.CharField(blank=True, max_length=250)),
                ('vehicle', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='certificates', to='fleet.vehicle')),
            ],
            options={
                'ordering': ['expiry_date'],
            },
        ),
    ]

```

### `fleet/migrations/__init__.py`
```python


```

### `fleet/templatetags/__init__.py`
```python


```

### `fleet/templatetags/status_tags.py`
```python
from django import template

register = template.Library()

BADGE_MAP = {
    "active": "badge-green",
    "available": "badge-green",
    "completed": "badge-green",
    "verified": "badge-green",
    "delivered": "badge-green",
    "approved": "badge-green",
    "confirmed": "badge-green",
    "inprogress": "badge-blue",
    "dispatched": "badge-blue",
    "intransit": "badge-blue",
    "invoiced": "badge-purple",
    "pendingapproval": "badge-amber",
    "submitted": "badge-amber",
    "duesoon": "badge-amber",
    "maintenance": "badge-amber",
    "planned": "badge-amber",
    "unsafe": "badge-red",
    "overdue": "badge-red",
    "rejected": "badge-red",
    "cancelled": "badge-red",
    "suspended": "badge-red",
    "critical": "badge-red",
    "major": "badge-red",
    "fail": "badge-red",
    "failed": "badge-red",
    "warning": "badge-red",
    "pass": "badge-green",
    "passed": "badge-green",
    "na": "badge-gray",
}

@register.filter
def status_badge(val):
    if not val:
        return "badge-gray"
    key = str(val).strip().lower().replace(" ", "")
    return BADGE_MAP.get(key, "badge-gray")

from decimal import Decimal, InvalidOperation

@register.filter
def fmt1(val):
    if val is None or val == "":
        return "0.0"
    try:
        d = Decimal(str(val))
        return f"{d:,.1f}"
    except (InvalidOperation, ValueError, TypeError):
        return val

```

### `release3/__init__.py`
```python


```

### `release3/admin.py`
```python
from django.contrib import admin
from .models import *

@admin.register(Tyre)
class TyreAdmin(admin.ModelAdmin):
    list_display=("serial_no","manufacturer","size","organization","status","current_tread_mm","retread_count")
    list_filter=("organization","status","manufacturer")
    search_fields=("serial_no","manufacturer","pattern","size")
@admin.register(TyreFitment)
class TyreFitmentAdmin(admin.ModelAdmin):
    list_display=("tyre","vehicle","position","fitted_at","removed_at")
    list_filter=("position","vehicle__organization")
@admin.register(TyreInspection)
class TyreInspectionAdmin(admin.ModelAdmin):
    list_display=("tyre","inspected_at","tread_depth_mm","condition","inspected_by")
    list_filter=("condition","tyre__organization")
@admin.register(PurchaseRequest)
class PurchaseRequestAdmin(admin.ModelAdmin):
    list_display=("request_no","organization","requested_by","required_by","status","approved_by")
    list_filter=("organization","status")
    search_fields=("request_no","justification")
@admin.register(PurchaseOrder)
class PurchaseOrderAdmin(admin.ModelAdmin):
    list_display=("po_no","organization","vendor","status","ordered_at","expected_at")
    list_filter=("organization","status")
for m in [VendorProfile,PurchaseRequestLine,GoodsReceipt,ReminderRule]:
    admin.site.register(m)

```

### `release3/apps.py`
```python
from django.apps import AppConfig

class Release3Config(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "release3"
    verbose_name = "Procurement & Tyres"

```

### `release3/forms.py`
```python
from django import forms
from .models import Tyre, TyreFitment, TyreInspection, PurchaseRequest, PurchaseRequestLine, PurchaseOrder, GoodsReceipt, VendorProfile, ReminderRule

class StyledForm(forms.ModelForm):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        for field in self.fields.values(): field.widget.attrs.setdefault("class","form-control")

class TyreForm(StyledForm):
    class Meta: model=Tyre; exclude=["organization"]
class TyreFitmentForm(StyledForm):
    class Meta: model=TyreFitment; fields="__all__"; widgets={"fitted_at":forms.DateInput(attrs={"type":"date"}),"removed_at":forms.DateInput(attrs={"type":"date"})}
class TyreInspectionForm(StyledForm):
    class Meta: model=TyreInspection; exclude=["inspected_by"]; widgets={"inspected_at":forms.DateInput(attrs={"type":"date"})}
class PurchaseRequestForm(StyledForm):
    class Meta: model=PurchaseRequest; exclude=["organization","requested_by","approved_by"]; widgets={"required_by":forms.DateInput(attrs={"type":"date"})}
class PurchaseRequestLineForm(StyledForm):
    class Meta: model=PurchaseRequestLine; exclude=["request"]
class PurchaseOrderForm(StyledForm):
    class Meta: model=PurchaseOrder; exclude=["organization"]; widgets={"ordered_at":forms.DateInput(attrs={"type":"date"}),"expected_at":forms.DateInput(attrs={"type":"date"})}
class GoodsReceiptForm(StyledForm):
    class Meta: model=GoodsReceipt; exclude=["organization","received_by"]; widgets={"received_at":forms.DateInput(attrs={"type":"date"})}
class VendorProfileForm(StyledForm):
    class Meta: model=VendorProfile; fields="__all__"
class ReminderRuleForm(StyledForm):
    class Meta: model=ReminderRule; exclude=["organization"]

```

### `release3/models.py`
```python
import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone
from fleet.models import Organization, Vehicle, InventoryItem, Vendor, WorkOrder

class TimeStamped(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta: abstract = True

class Tyre(TimeStamped):
    STATUS = [("InStock","In stock"),("Fitted","Fitted"),("Repair","Under repair"),("Retread","Retread"),("Disposed","Disposed")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="tyres")
    serial_no = models.CharField(max_length=80)
    manufacturer = models.CharField(max_length=80)
    pattern = models.CharField(max_length=80, blank=True)
    size = models.CharField(max_length=40)
    purchase_date = models.DateField(null=True, blank=True)
    purchase_cost = models.DecimalField(max_digits=18, decimal_places=2, default=0, validators=[MinValueValidator(0)])
    status = models.CharField(max_length=20, choices=STATUS, default="InStock")
    current_tread_mm = models.DecimalField(max_digits=5, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    retread_count = models.PositiveSmallIntegerField(default=0)
    notes = models.CharField(max_length=250, blank=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["organization","serial_no"], name="r3_uq_tyre_org_serial")]
        ordering = ["serial_no"]
    def __str__(self): return f"{self.serial_no} - {self.manufacturer} {self.size}"

class TyreFitment(TimeStamped):
    POSITIONS = [("FL","Front left"),("FR","Front right"),("RL1","Rear left 1"),("RL2","Rear left 2"),("RR1","Rear right 1"),("RR2","Rear right 2"),("SP","Spare")]
    tyre = models.ForeignKey(Tyre, on_delete=models.PROTECT, related_name="fitments")
    vehicle = models.ForeignKey(Vehicle, on_delete=models.PROTECT, related_name="tyre_fitments")
    position = models.CharField(max_length=10, choices=POSITIONS)
    fitted_at = models.DateField(default=timezone.localdate)
    fitted_odometer_km = models.DecimalField(max_digits=12, decimal_places=1, validators=[MinValueValidator(0)])
    removed_at = models.DateField(null=True, blank=True)
    removed_odometer_km = models.DecimalField(max_digits=12, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    removal_reason = models.CharField(max_length=150, blank=True)
    class Meta: ordering = ["-fitted_at"]
    def clean(self):
        if self.tyre.organization_id != self.vehicle.organization_id: raise ValidationError("Tyre and vehicle must belong to the same organization.")
        if self.removed_at and self.removed_at < self.fitted_at: raise ValidationError("Removal date cannot precede fitment date.")
        if self.removed_odometer_km is not None and self.removed_odometer_km < self.fitted_odometer_km: raise ValidationError("Removal odometer cannot be lower than fitment odometer.")
    def __str__(self): return f"{self.tyre.serial_no} on {self.vehicle} ({self.position})"

class TyreInspection(TimeStamped):
    tyre = models.ForeignKey(Tyre, on_delete=models.PROTECT, related_name="inspections")
    inspected_at = models.DateField(default=timezone.localdate)
    tread_depth_mm = models.DecimalField(max_digits=5, decimal_places=1, validators=[MinValueValidator(0)])
    pressure_kpa = models.DecimalField(max_digits=7, decimal_places=1, null=True, blank=True, validators=[MinValueValidator(0)])
    condition = models.CharField(max_length=30, choices=[("Good","Good"),("Monitor","Monitor"),("Repair","Repair"),("Replace","Replace")])
    notes = models.CharField(max_length=250, blank=True)
    inspected_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    class Meta: ordering = ["-inspected_at"]

class VendorProfile(TimeStamped):
    vendor = models.OneToOneField(Vendor, on_delete=models.PROTECT, related_name="release3_profile")
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    tax_id = models.CharField(max_length=60, blank=True)
    payment_terms_days = models.PositiveSmallIntegerField(default=30)
    approved = models.BooleanField(default=False)
    rating = models.PositiveSmallIntegerField(default=3)
    def clean(self):
        if not 1 <= self.rating <= 5: raise ValidationError("Vendor rating must be from 1 to 5.")

class PurchaseRequest(TimeStamped):
    STATUS = [("Draft","Draft"),("Submitted","Submitted"),("Approved","Approved"),("Rejected","Rejected"),("Ordered","Ordered"),("Closed","Closed")]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization = models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="purchase_requests")
    request_no = models.CharField(max_length=40)
    requested_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="release3_purchase_requests")
    required_by = models.DateField()
    status = models.CharField(max_length=20, choices=STATUS, default="Draft")
    justification = models.TextField()
    work_order = models.ForeignKey(WorkOrder, on_delete=models.PROTECT, null=True, blank=True)
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, null=True, blank=True, related_name="release3_approved_requests")
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","request_no"], name="r3_uq_pr_org_no")]
        ordering=["-created_at"]
    def clean(self):
        if self.approved_by_id and self.approved_by_id == self.requested_by_id: raise ValidationError("Requester cannot approve their own purchase request.")
    def __str__(self): return self.request_no

class PurchaseRequestLine(TimeStamped):
    request = models.ForeignKey(PurchaseRequest, on_delete=models.PROTECT, related_name="lines")
    item = models.ForeignKey(InventoryItem, on_delete=models.PROTECT)
    quantity = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])
    estimated_unit_cost = models.DecimalField(max_digits=18, decimal_places=2, validators=[MinValueValidator(0)])
    notes = models.CharField(max_length=200, blank=True)

class PurchaseOrder(TimeStamped):
    STATUS=[("Draft","Draft"),("Issued","Issued"),("PartReceived","Partially received"),("Received","Received"),("Cancelled","Cancelled")]
    id=models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="purchase_orders")
    po_no=models.CharField(max_length=40)
    request=models.ForeignKey(PurchaseRequest, on_delete=models.PROTECT, related_name="orders")
    vendor=models.ForeignKey(Vendor, on_delete=models.PROTECT, related_name="purchase_orders")
    status=models.CharField(max_length=20, choices=STATUS, default="Draft")
    ordered_at=models.DateField(default=timezone.localdate)
    expected_at=models.DateField(null=True, blank=True)
    currency=models.CharField(max_length=3, default="UGX")
    terms=models.CharField(max_length=250, blank=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","po_no"], name="r3_uq_po_org_no")]
        ordering=["-ordered_at"]
    def clean(self):
        if self.request.organization_id != self.organization_id or self.vendor.organization_id != self.organization_id: raise ValidationError("Purchase order, request and vendor must share one organization.")
    def __str__(self): return self.po_no

class GoodsReceipt(TimeStamped):
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT)
    receipt_no=models.CharField(max_length=40)
    purchase_order=models.ForeignKey(PurchaseOrder, on_delete=models.PROTECT, related_name="receipts")
    received_at=models.DateField(default=timezone.localdate)
    received_by=models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    delivery_note=models.CharField(max_length=80, blank=True)
    notes=models.CharField(max_length=250, blank=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","receipt_no"], name="r3_uq_grn_org_no")]

class ReminderRule(TimeStamped):
    CATEGORY=[("VehicleCertificate","Vehicle certificate"),("DriverCertificate","Driver certificate"),("Maintenance","Maintenance"),("Stock","Low stock"),("PurchaseOrder","Purchase order")]
    organization=models.ForeignKey(Organization, on_delete=models.PROTECT, related_name="release3_reminder_rules")
    category=models.CharField(max_length=30, choices=CATEGORY)
    warning_days=models.PositiveSmallIntegerField(default=30)
    critical_days=models.PositiveSmallIntegerField(default=7)
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","category"], name="r3_uq_reminder_rule")]

```

### `release3/urls.py`
```python
from django.urls import path
from . import views
urlpatterns=[
 path("",views.dashboard,name="release3_dashboard"),
 path("records/<str:kind>/",views.records,name="release3_records"),
 path("records/<str:kind>/new/",views.record_edit,name="release3_new"),
 path("records/<str:kind>/<str:pk>/edit/",views.record_edit,name="release3_edit"),
 path("purchase-requests/<uuid:pk>/approve/",views.approve_request,name="release3_approve_request"),
]

```

### `release3/views.py`
```python
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import F, Sum
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import *
from .models import *


def _org(request):
    if getattr(request, "is_all_orgs", False):
        return None
    org = getattr(request, "org", None)
    if org is None:
        from fleet.models import Organization
        org = Organization.objects.order_by("name").first()
        if org is None:
            raise PermissionDenied("No organization configured.")
    return org


def _require_single_org_write(request, kind="tyres"):
    if getattr(request, "is_all_orgs", False) or getattr(request, "org", None) is None:
        messages.error(request, "All Organizations is read-only. Select one organization before modifying Procurement records.")
        return redirect("release3_records", kind=kind)
    return None


def _can(request, action="view"):
    if request.user.is_superuser or request.user.is_staff:
        return True
    perms = getattr(request, "perms", {})
    return action == "view" or bool(perms.get({"create": "can_create", "edit": "can_edit", "approve": "can_approve"}.get(action, "can_edit")))


@login_required
def dashboard(request):
    org = _org(request)
    today = timezone.localdate()
    soon = today + timezone.timedelta(days=30)

    tyres = Tyre.objects.filter(organization=org) if org else Tyre.objects.all()
    tyre_insps = TyreInspection.objects.filter(tyre__organization=org) if org else TyreInspection.objects.all()
    prs = PurchaseRequest.objects.filter(organization=org) if org else PurchaseRequest.objects.all()
    pos = PurchaseOrder.objects.filter(organization=org) if org else PurchaseOrder.objects.all()

    return render(request, "release3/dashboard.html", {
        "title": "Procurement & Tyres",
        "tyres": tyres.count(),
        "tyres_replace": tyre_insps.filter(condition="Replace").count(),
        "requests_pending": prs.filter(status__in=["Submitted", "Approved"]).count(),
        "orders_due": pos.filter(status__in=["Issued", "PartReceived"], expected_at__lte=soon).count(),
        "recent_requests": prs[:8],
        "recent_orders": pos[:8],
    })


CONFIG = {
    "tyres": (Tyre, TyreForm, "Tyres"),
    "fitments": (TyreFitment, TyreFitmentForm, "Tyre fitments"),
    "tyre-inspections": (TyreInspection, TyreInspectionForm, "Tyre inspections"),
    "vendors": (VendorProfile, VendorProfileForm, "Vendor profiles"),
    "purchase-requests": (PurchaseRequest, PurchaseRequestForm, "Purchase requests"),
    "purchase-orders": (PurchaseOrder, PurchaseOrderForm, "Purchase orders"),
    "goods-receipts": (GoodsReceipt, GoodsReceiptForm, "Goods receipts"),
    "reminder-rules": (ReminderRule, ReminderRuleForm, "Reminder rules"),
}


def _qs(model, org):
    names = {f.name for f in model._meta.fields}
    if org is None:
        return model.objects.all()
    if "organization" in names:
        return model.objects.filter(organization=org)
    if "tyre" in names:
        return model.objects.filter(tyre__organization=org)
    if "vendor" in names:
        return model.objects.filter(vendor__organization=org)
    return model.objects.none()


@login_required
def records(request, kind):
    if kind not in CONFIG:
        raise PermissionDenied
    model, form, title = CONFIG[kind]
    return render(request, "release3/list.html", {"title": title, "kind": kind, "rows": _qs(model, _org(request))[:250]})


@login_required
def record_edit(request, kind, pk=None):
    if kind not in CONFIG:
        raise PermissionDenied
    blocked = _require_single_org_write(request, kind)
    if blocked:
        return blocked
    if not _can(request, "edit" if pk else "create"):
        raise PermissionDenied
    model, form_class, title = CONFIG[kind]
    org = _org(request)
    obj = get_object_or_404(_qs(model, org), pk=pk) if pk else None
    form = form_class(request.POST or None, instance=obj)
    if form.is_valid():
        row = form.save(commit=False)
        if hasattr(row, "organization_id") and not row.organization_id:
            row.organization = org
        if isinstance(row, PurchaseRequest) and not row.requested_by_id:
            row.requested_by = request.user
        if isinstance(row, TyreInspection) and not row.inspected_by_id:
            row.inspected_by = request.user
        if isinstance(row, GoodsReceipt) and not row.received_by_id:
            row.received_by = request.user
        row.full_clean()
        row.save()
        messages.success(request, f"{title[:-1]} saved.")
        return redirect("release3_records", kind=kind)
    return render(request, "release3/form.html", {"title": f"{'Edit' if obj else 'New'} {title[:-1]}", "kind": kind, "form": form})


@login_required
def approve_request(request, pk):
    if request.method != "POST" or not _can(request, "approve"):
        raise PermissionDenied
    blocked = _require_single_org_write(request, "purchase-requests")
    if blocked:
        return blocked
    pr = get_object_or_404(PurchaseRequest, organization=_org(request), pk=pk)
    if pr.requested_by_id == request.user.id:
        raise PermissionDenied("Requester cannot approve their own request.")
    if pr.status != "Submitted":
        raise PermissionDenied("Only submitted requests can be approved.")
    pr.status = "Approved"
    pr.approved_by = request.user
    pr.full_clean()
    pr.save(update_fields=["status", "approved_by", "updated_at"])
    messages.success(request, f"{pr.request_no} approved.")
    return redirect("release3_records", kind="purchase-requests")

```

### `release3/migrations/0001_initial.py`
```python
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.core.validators
import django.utils.timezone
import decimal, uuid

class Migration(migrations.Migration):
    initial=True
    dependencies=[("fleet","0015_vehiclecertificate"),migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations=[
      migrations.CreateModel(name="Tyre",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.UUIDField(default=uuid.uuid4,editable=False,primary_key=True,serialize=False)),("serial_no",models.CharField(max_length=80)),("manufacturer",models.CharField(max_length=80)),("pattern",models.CharField(blank=True,max_length=80)),("size",models.CharField(max_length=40)),("purchase_date",models.DateField(blank=True,null=True)),("purchase_cost",models.DecimalField(decimal_places=2,default=0,max_digits=18,validators=[django.core.validators.MinValueValidator(0)])),("status",models.CharField(choices=[("InStock","In stock"),("Fitted","Fitted"),("Repair","Under repair"),("Retread","Retread"),("Disposed","Disposed")],default="InStock",max_length=20)),("current_tread_mm",models.DecimalField(blank=True,decimal_places=1,max_digits=5,null=True,validators=[django.core.validators.MinValueValidator(0)])),("retread_count",models.PositiveSmallIntegerField(default=0)),("notes",models.CharField(blank=True,max_length=250)),("organization",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="tyres",to="fleet.organization"))],options={"ordering":["serial_no"]}),
      migrations.AddConstraint(model_name="tyre",constraint=models.UniqueConstraint(fields=("organization","serial_no"),name="r3_uq_tyre_org_serial")),
      migrations.CreateModel(name="VendorProfile",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("email",models.EmailField(blank=True,max_length=254)),("phone",models.CharField(blank=True,max_length=40)),("tax_id",models.CharField(blank=True,max_length=60)),("payment_terms_days",models.PositiveSmallIntegerField(default=30)),("approved",models.BooleanField(default=False)),("rating",models.PositiveSmallIntegerField(default=3)),("vendor",models.OneToOneField(on_delete=django.db.models.deletion.PROTECT,related_name="release3_profile",to="fleet.vendor"))]),
      migrations.CreateModel(name="PurchaseRequest",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.UUIDField(default=uuid.uuid4,editable=False,primary_key=True,serialize=False)),("request_no",models.CharField(max_length=40)),("required_by",models.DateField()),("status",models.CharField(choices=[("Draft","Draft"),("Submitted","Submitted"),("Approved","Approved"),("Rejected","Rejected"),("Ordered","Ordered"),("Closed","Closed")],default="Draft",max_length=20)),("justification",models.TextField()),("approved_by",models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,related_name="release3_approved_requests",to=settings.AUTH_USER_MODEL)),("organization",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="purchase_requests",to="fleet.organization")),("requested_by",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="release3_purchase_requests",to=settings.AUTH_USER_MODEL)),("work_order",models.ForeignKey(blank=True,null=True,on_delete=django.db.models.deletion.PROTECT,to="fleet.workorder"))],options={"ordering":["-created_at"]}),
      migrations.AddConstraint(model_name="purchaserequest",constraint=models.UniqueConstraint(fields=("organization","request_no"),name="r3_uq_pr_org_no")),
      migrations.CreateModel(name="PurchaseRequestLine",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("quantity",models.DecimalField(decimal_places=2,max_digits=12,validators=[django.core.validators.MinValueValidator(decimal.Decimal("0.01"))])),("estimated_unit_cost",models.DecimalField(decimal_places=2,max_digits=18,validators=[django.core.validators.MinValueValidator(0)])),("notes",models.CharField(blank=True,max_length=200)),("item",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to="fleet.inventoryitem")),("request",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="lines",to="release3.purchaserequest"))]),
      migrations.CreateModel(name="PurchaseOrder",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.UUIDField(default=uuid.uuid4,editable=False,primary_key=True,serialize=False)),("po_no",models.CharField(max_length=40)),("status",models.CharField(choices=[("Draft","Draft"),("Issued","Issued"),("PartReceived","Partially received"),("Received","Received"),("Cancelled","Cancelled")],default="Draft",max_length=20)),("ordered_at",models.DateField(default=django.utils.timezone.localdate)),("expected_at",models.DateField(blank=True,null=True)),("currency",models.CharField(default="UGX",max_length=3)),("terms",models.CharField(blank=True,max_length=250)),("organization",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="purchase_orders",to="fleet.organization")),("request",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="orders",to="release3.purchaserequest")),("vendor",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="purchase_orders",to="fleet.vendor"))],options={"ordering":["-ordered_at"]}),
      migrations.AddConstraint(model_name="purchaseorder",constraint=models.UniqueConstraint(fields=("organization","po_no"),name="r3_uq_po_org_no")),
      migrations.CreateModel(name="GoodsReceipt",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("receipt_no",models.CharField(max_length=40)),("received_at",models.DateField(default=django.utils.timezone.localdate)),("delivery_note",models.CharField(blank=True,max_length=80)),("notes",models.CharField(blank=True,max_length=250)),("organization",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to="fleet.organization")),("purchase_order",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="receipts",to="release3.purchaseorder")),("received_by",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to=settings.AUTH_USER_MODEL))]),
      migrations.AddConstraint(model_name="goodsreceipt",constraint=models.UniqueConstraint(fields=("organization","receipt_no"),name="r3_uq_grn_org_no")),
      migrations.CreateModel(name="ReminderRule",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("category",models.CharField(choices=[("VehicleCertificate","Vehicle certificate"),("DriverCertificate","Driver certificate"),("Maintenance","Maintenance"),("Stock","Low stock"),("PurchaseOrder","Purchase order")],max_length=30)),("warning_days",models.PositiveSmallIntegerField(default=30)),("critical_days",models.PositiveSmallIntegerField(default=7)),("active",models.BooleanField(default=True)),("organization",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="release3_reminder_rules",to="fleet.organization"))]),
      migrations.AddConstraint(model_name="reminderrule",constraint=models.UniqueConstraint(fields=("organization","category"),name="r3_uq_reminder_rule")),
      migrations.CreateModel(name="TyreFitment",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("position",models.CharField(choices=[("FL","Front left"),("FR","Front right"),("RL1","Rear left 1"),("RL2","Rear left 2"),("RR1","Rear right 1"),("RR2","Rear right 2"),("SP","Spare")],max_length=10)),("fitted_at",models.DateField(default=django.utils.timezone.localdate)),("fitted_odometer_km",models.DecimalField(decimal_places=1,max_digits=12,validators=[django.core.validators.MinValueValidator(0)])),("removed_at",models.DateField(blank=True,null=True)),("removed_odometer_km",models.DecimalField(blank=True,decimal_places=1,max_digits=12,null=True,validators=[django.core.validators.MinValueValidator(0)])),("removal_reason",models.CharField(blank=True,max_length=150)),("tyre",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="fitments",to="release3.tyre")),("vehicle",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="tyre_fitments",to="fleet.vehicle"))],options={"ordering":["-fitted_at"]}),
      migrations.CreateModel(name="TyreInspection",fields=[("created_at",models.DateTimeField(auto_now_add=True)),("updated_at",models.DateTimeField(auto_now=True)),("id",models.BigAutoField(auto_created=True,primary_key=True,serialize=False,verbose_name="ID")),("inspected_at",models.DateField(default=django.utils.timezone.localdate)),("tread_depth_mm",models.DecimalField(decimal_places=1,max_digits=5,validators=[django.core.validators.MinValueValidator(0)])),("pressure_kpa",models.DecimalField(blank=True,decimal_places=1,max_digits=7,null=True,validators=[django.core.validators.MinValueValidator(0)])),("condition",models.CharField(choices=[("Good","Good"),("Monitor","Monitor"),("Repair","Repair"),("Replace","Replace")],max_length=30)),("notes",models.CharField(blank=True,max_length=250)),("inspected_by",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,to=settings.AUTH_USER_MODEL)),("tyre",models.ForeignKey(on_delete=django.db.models.deletion.PROTECT,related_name="inspections",to="release3.tyre"))],options={"ordering":["-inspected_at"]}),
    ]

```

### `release3/migrations/__init__.py`
```python


```

### `release3/static/release3/release3.css`
```css
.r3-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:16px}.r3-kpis .card{padding:16px}.r3-kpis b{display:block;color:#66778a}.r3-kpis strong{display:block;font-size:30px;margin-top:8px;color:#174f80}.r3-links{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.r3-links a{padding:16px;border:1px solid #cbd5df;border-radius:7px;background:#fff;color:#145f9b;font-weight:600;text-decoration:none}.r3-links a:hover{background:#e6f1fc}.r3-heading{display:flex;justify-content:space-between;align-items:center}.r3-form{max-width:900px;padding:18px}.r3-form p{display:grid;grid-template-columns:220px 1fr;gap:12px;align-items:center}.r3-form .helptext{grid-column:2}.r3-form ul.errorlist{grid-column:2;color:#b42318}@media(max-width:900px){.r3-kpis,.r3-links{grid-template-columns:1fr 1fr}.r3-form p{grid-template-columns:1fr}.r3-form .helptext,.r3-form ul.errorlist{grid-column:1}}@media(max-width:520px){.r3-kpis,.r3-links{grid-template-columns:1fr}}

```

### `release3/templates/release3/dashboard.html`
```html
{% extends "base.html" %}{% block title %}Procurement & Tyres | ApexFleet{% endblock %}{% block content %}
<div class="r3-kpis"><div class="card"><b>Tyres</b><strong>{{ tyres }}</strong></div><div class="card"><b>Replace flagged</b><strong>{{ tyres_replace }}</strong></div><div class="card"><b>Requests pending</b><strong>{{ requests_pending }}</strong></div><div class="card"><b>Orders due soon</b><strong>{{ orders_due }}</strong></div></div>
<div class="r3-links">
<a href="{% url 'release3_records' 'tyres' %}">Tyre register</a><a href="{% url 'release3_records' 'fitments' %}">Fitments</a><a href="{% url 'release3_records' 'tyre-inspections' %}">Tyre inspections</a><a href="{% url 'release3_records' 'vendors' %}">Vendor profiles</a><a href="{% url 'release3_records' 'purchase-requests' %}">Purchase requests</a><a href="{% url 'release3_records' 'purchase-orders' %}">Purchase orders</a><a href="{% url 'release3_records' 'goods-receipts' %}">Goods receipts</a><a href="{% url 'release3_records' 'reminder-rules' %}">Reminder rules</a>
</div>
{% endblock %}

```

### `release3/templates/release3/form.html`
```html
{% extends "base.html" %}
{% block title %}{{ title }} | ApexFleet{% endblock %}
{% block header_title %}{{ title }}{% endblock %}
{% block content %}
<div class="heading" style="display:flex; justify-content:flex-end; margin-bottom:12px;">
  </div>

<form id="apexfleet-procurement-form" method="post" enctype="multipart/form-data" class="card form-card">
  {% csrf_token %}

  {% if form.non_field_errors %}
    <div class="alert-error">
      {% for err in form.non_field_errors %}{{ err }}<br>{% endfor %}
    </div>
  {% endif %}

  <div class="form-grid">
    {% for field in form %}
      <div class="form-group {% if field.field.widget.input_type == 'textarea' or field.name == 'justification' or field.name == 'notes' %}span-2{% endif %}">
        <label for="{{ field.id_for_label }}">
          {{ field.label }}
          {% if field.field.required %}<span class="req">*</span>{% endif %}
        </label>
        {{ field }}
        {% if field.help_text %}
          <small class="help-text">{{ field.help_text }}</small>
        {% endif %}
        {% for error in field.errors %}
          <div class="field-error">{{ error }}</div>
        {% endfor %}
      </div>
    {% endfor %}
  </div>

  <div class="form-actions">
    <a href="{% url 'release3_records' kind %}" class="button secondary">Cancel</a>
  </div>
</form>
{% endblock %}

```

### `release3/templates/release3/list.html`
```html
{% extends "base.html" %}
{% block title %}{{ title }} | ApexFleet{% endblock %}
{% block content %}
<div class="heading" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:16px;">
  
  {% if not request.is_all_orgs %}
    {% endif %}
</div>

<div class="card" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 14px;margin-bottom:14px;">
  <input type="search" id="relLiveSearch" placeholder="Type to search {{ title|lower }} in real time..." style="flex:1 1 240px;height:36px;">
  <select id="relLiveSort" style="height:36px;min-width:170px;">
    <option value="-created">Newest First</option>
    <option value="created">Oldest First</option>
    <option value="alpha_asc">Name (A → Z)</option>
    <option value="alpha_desc">Name (Z → A)</option>
  </select>
</div>

<div class="card tablewrap">
  <table>
    <thead>
      <tr>
        <th>Record</th>
        <th>Created</th>
        <th>Updated</th>
        <th style="text-align:right;">Action</th>
      </tr>
    </thead>
    <tbody id="relLiveBody">
      {% for row in rows %}
        <tr data-label="{{ row|lower }}" data-created="{{ row.created_at|date:'U' }}">
          <td><strong>{{ row }}</strong></td>
          <td>{{ row.created_at|date:"Y-m-d H:i" }}</td>
          <td>{{ row.updated_at|date:"Y-m-d H:i" }}</td>
          <td style="text-align:right;">
            {% if not request.is_all_orgs %}
              <a class="button secondary" style="height:30px;min-height:30px;padding:0 10px;font-size:12px;" href="{% url 'release3_edit' kind row.pk %}">Edit</a>
            {% endif %}
            {% if not request.is_all_orgs and kind == 'purchase-requests' and row.status == 'Submitted' %}
              <form method="post" action="{% url 'release3_approve_request' row.pk %}" style="display:inline;">{% csrf_token %}<button type="submit" class="button">Approve</button></form>
            {% endif %}
          </td>
        </tr>
      {% empty %}
        <tr><td colspan="4" style="text-align:center;padding:24px;color:#64748b;">No records yet.</td></tr>
      {% endfor %}
    </tbody>
  </table>
</div>
{% endblock %}

```

### `release4/__init__.py`
```python


```

### `release4/admin.py`
```python
from django.contrib import admin
from .models import *
@admin.register(Workshop)
class WorkshopAdmin(admin.ModelAdmin):list_display=("code","name","organization","location","active");list_filter=("organization","active")
@admin.register(ServiceBay)
class ServiceBayAdmin(admin.ModelAdmin):list_display=("code","workshop","bay_type","capacity_tonnes","active");list_filter=("bay_type","active","workshop__organization")
@admin.register(BayBooking)
class BayBookingAdmin(admin.ModelAdmin):list_display=("bay","work_order","technician","starts_at","ends_at","status");list_filter=("organization","status")
@admin.register(SupplierInvoice)
class SupplierInvoiceAdmin(admin.ModelAdmin):list_display=("invoice_no","vendor","purchase_order","invoice_date","due_date","total","status");list_filter=("organization","status")
for m in [TechnicianProfile,CostCentre,FleetBudget]:admin.site.register(m)

@admin.register(WorkOrderTechnicianAssignment)
class WorkOrderTechnicianAssignmentAdmin(admin.ModelAdmin):
    list_display=("work_order","technician","lead_mechanic","active","assigned_by","created_at")
    list_filter=("active","lead_mechanic","technician__organization")
    search_fields=("work_order__work_order_no","technician__employee_no","technician__user__username")

```

### `release4/apps.py`
```python
from django.apps import AppConfig
class Release4Config(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "release4"
    verbose_name = "Workshops & Budgets"

```

### `release4/forms.py`
```python
from django import forms
from .models import *
class StyledForm(forms.ModelForm):
    def __init__(self,*a,**kw):
        super().__init__(*a,**kw)
        for f in self.fields.values(): f.widget.attrs.setdefault("class","form-control")
class WorkshopForm(StyledForm):
    class Meta:model=Workshop;exclude=["organization"]
class ServiceBayForm(StyledForm):
    class Meta:model=ServiceBay;fields="__all__"
class TechnicianProfileForm(StyledForm):
    class Meta:model=TechnicianProfile;exclude=["organization"]
class BayBookingForm(StyledForm):
    class Meta:model=BayBooking;exclude=["organization"];widgets={"starts_at":forms.DateTimeInput(attrs={"type":"datetime-local"}),"ends_at":forms.DateTimeInput(attrs={"type":"datetime-local"})}
class CostCentreForm(StyledForm):
    class Meta:model=CostCentre;exclude=["organization"]
class FleetBudgetForm(StyledForm):
    class Meta:model=FleetBudget;exclude=["organization"]
class SupplierInvoiceForm(StyledForm):
    class Meta:model=SupplierInvoice;exclude=["organization","approved_by"];widgets={"invoice_date":forms.DateInput(attrs={"type":"date"}),"due_date":forms.DateInput(attrs={"type":"date"})}

```

### `release4/models.py`
```python
import uuid
from decimal import Decimal
from django.conf import settings
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.db.models import Sum
from django.utils import timezone
from fleet.models import Organization, Location, WorkOrder, Department, Vendor
from release3.models import PurchaseOrder, GoodsReceipt

class TimeStamped(models.Model):
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta: abstract=True

class Workshop(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="workshops")
    code=models.CharField(max_length=30)
    name=models.CharField(max_length=120)
    location=models.ForeignKey(Location,on_delete=models.PROTECT)
    active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","code"],name="r4_uq_workshop_org_code")]
        ordering=["code"]
    def __str__(self): return f"{self.code} - {self.name}"

class ServiceBay(TimeStamped):
    BAY_TYPES=[("General","General service"),("Heavy","Heavy repair"),("Inspection","Inspection"),("Tyre","Tyre bay"),("Wash","Wash bay")]
    workshop=models.ForeignKey(Workshop,on_delete=models.PROTECT,related_name="bays")
    code=models.CharField(max_length=30)
    bay_type=models.CharField(max_length=20,choices=BAY_TYPES,default="General")
    capacity_tonnes=models.DecimalField(max_digits=8,decimal_places=1,null=True,blank=True,validators=[MinValueValidator(0)])
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["workshop","code"],name="r4_uq_bay_workshop_code")]
    def __str__(self): return f"{self.workshop.code}/{self.code}"

class TechnicianProfile(TimeStamped):
    SKILLS=[("General","General mechanic"),("Electrical","Auto electrical"),("Tyre","Tyre technician"),("Body","Body repair"),("Inspection","Inspector")]
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    user=models.OneToOneField(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="technician_profile")
    employee_no=models.CharField(max_length=40)
    primary_skill=models.CharField(max_length=20,choices=SKILLS)
    hourly_rate=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","employee_no"],name="r4_uq_technician_org_employee")]
    def __str__(self): return f"{self.employee_no} - {self.user.get_full_name() or self.user.username}"

class BayBooking(TimeStamped):
    STATUS=[("Planned","Planned"),("Confirmed","Confirmed"),("InProgress","In progress"),("Completed","Completed"),("Cancelled","Cancelled")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    bay=models.ForeignKey(ServiceBay,on_delete=models.PROTECT,related_name="bookings")
    work_order=models.ForeignKey(WorkOrder,on_delete=models.PROTECT,related_name="bay_bookings")
    technician=models.ForeignKey(TechnicianProfile,on_delete=models.PROTECT,null=True,blank=True)
    starts_at=models.DateTimeField()
    ends_at=models.DateTimeField()
    status=models.CharField(max_length=20,choices=STATUS,default="Planned")
    notes=models.CharField(max_length=250,blank=True)
    class Meta: ordering=["-starts_at"]
    def clean(self):
        if self.ends_at <= self.starts_at: raise ValidationError("Booking end must be after start.")
        if self.bay.workshop.organization_id != self.organization_id or self.work_order.organization_id != self.organization_id: raise ValidationError("Booking, bay and work order must share one organization.")
        clash=BayBooking.objects.exclude(pk=self.pk).filter(bay=self.bay,status__in=["Planned","Confirmed","InProgress"],starts_at__lt=self.ends_at,ends_at__gt=self.starts_at)
        if clash.exists(): raise ValidationError("This service bay is already booked during the selected time.")
    def __str__(self): return f"{self.bay} - {self.work_order}"

class CostCentre(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="cost_centres")
    code=models.CharField(max_length=30)
    name=models.CharField(max_length=120)
    department=models.ForeignKey(Department,on_delete=models.PROTECT,null=True,blank=True)
    active=models.BooleanField(default=True)
    class Meta: constraints=[models.UniqueConstraint(fields=["organization","code"],name="r4_uq_costcentre_org_code")]
    def __str__(self): return f"{self.code} - {self.name}"

class FleetBudget(TimeStamped):
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT)
    cost_centre=models.ForeignKey(CostCentre,on_delete=models.PROTECT,related_name="budgets")
    fiscal_year=models.PositiveSmallIntegerField()
    category=models.CharField(max_length=30,choices=[("Maintenance","Maintenance"),("Fuel","Fuel"),("Tyres","Tyres"),("Procurement","Procurement"),("Compliance","Compliance")])
    amount=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
    class Meta: constraints=[models.UniqueConstraint(fields=["cost_centre","fiscal_year","category"],name="r4_uq_budget_period_category")]
    def __str__(self): return f"{self.cost_centre.code} {self.fiscal_year} {self.category}"

class SupplierInvoice(TimeStamped):
    STATUS=[("Draft","Draft"),("Matched","Matched"),("Exception","Exception"),("Approved","Approved"),("Paid","Paid")]
    id=models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    organization=models.ForeignKey(Organization,on_delete=models.PROTECT,related_name="supplier_invoices")
    invoice_no=models.CharField(max_length=60)
    vendor=models.ForeignKey(Vendor,on_delete=models.PROTECT)
    purchase_order=models.ForeignKey(PurchaseOrder,on_delete=models.PROTECT,related_name="invoices")
    goods_receipt=models.ForeignKey(GoodsReceipt,on_delete=models.PROTECT,null=True,blank=True,related_name="invoices")
    invoice_date=models.DateField(default=timezone.localdate)
    due_date=models.DateField()
    currency=models.CharField(max_length=3,default="UGX")
    subtotal=models.DecimalField(max_digits=18,decimal_places=2,validators=[MinValueValidator(0)])
    tax=models.DecimalField(max_digits=18,decimal_places=2,default=0,validators=[MinValueValidator(0)])
    status=models.CharField(max_length=20,choices=STATUS,default="Draft")
    approved_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,null=True,blank=True)
    cost_centre=models.ForeignKey(CostCentre,on_delete=models.PROTECT)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["organization","vendor","invoice_no"],name="r4_uq_invoice_vendor_no")]
        ordering=["-invoice_date"]
    @property
    def total(self): return self.subtotal+self.tax
    def clean(self):
        if self.vendor.organization_id != self.organization_id or self.purchase_order.organization_id != self.organization_id: raise ValidationError("Invoice, vendor and purchase order must share one organization.")
        if self.goods_receipt_id and self.goods_receipt.purchase_order_id != self.purchase_order_id: raise ValidationError("Goods receipt must belong to the selected purchase order.")
        if self.approved_by_id and self.status not in {"Approved","Paid"}: raise ValidationError("Approver is only allowed for approved or paid invoices.")
    def __str__(self): return f"{self.invoice_no} - {self.vendor}"

class WorkOrderTechnicianAssignment(TimeStamped):
    """Tenant-safe many-to-many assignment of registered technicians to work orders."""
    work_order=models.ForeignKey(WorkOrder,on_delete=models.CASCADE,related_name="technician_assignments")
    technician=models.ForeignKey(TechnicianProfile,on_delete=models.PROTECT,related_name="work_order_assignments")
    assigned_by=models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.PROTECT,related_name="mechanic_assignments_made",null=True,blank=True)
    lead_mechanic=models.BooleanField(default=False)
    active=models.BooleanField(default=True)
    class Meta:
        constraints=[models.UniqueConstraint(fields=["work_order","technician"],name="r4_uq_workorder_technician")]
        ordering=["-lead_mechanic","technician__employee_no"]
    def clean(self):
        if self.work_order.organization_id != self.technician.organization_id:
            raise ValidationError("Work order and technician must belong to the same organization.")
    def __str__(self):
        return f"{self.work_order} - {self.technician}"

```

### `release4/urls.py`
```python
from django.urls import path
from . import views
urlpatterns=[path("",views.dashboard,name="release4_dashboard"),path("records/<str:kind>/",views.records,name="release4_records"),path("records/<str:kind>/new/",views.edit,name="release4_new"),path("records/<str:kind>/<str:pk>/edit/",views.edit,name="release4_edit"),path("invoices/<uuid:pk>/approve/",views.approve_invoice,name="release4_approve_invoice")]

```

### `release4/views.py`
```python
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Sum
from django.shortcuts import get_object_or_404,redirect,render
from django.utils import timezone
from .forms import *
from .models import *

def org(request, *, write=False):
    value=getattr(request,"org",None)
    aggregate=getattr(request,"is_all_orgs",False)
    if write and (aggregate or value is None):
        raise PermissionDenied("All Organizations is read-only. Select one organization before changing Workshop records.")
    if value is None and not aggregate:
        raise PermissionDenied("Select an organization to use Workshop.")
    return value

def can(request,action="view"):
    if request.user.is_superuser or request.user.is_staff:return True
    return action=="view" or bool(getattr(request,"perms",{}).get({"create":"can_create","edit":"can_edit","approve":"can_approve"}.get(action,"can_edit")))

CONFIG={"workshops":(Workshop,WorkshopForm,"Workshops"),"bays":(ServiceBay,ServiceBayForm,"Service bays"),"technicians":(TechnicianProfile,TechnicianProfileForm,"Technicians"),"bookings":(BayBooking,BayBookingForm,"Bay bookings"),"cost-centres":(CostCentre,CostCentreForm,"Cost centres"),"budgets":(FleetBudget,FleetBudgetForm,"Fleet budgets"),"invoices":(SupplierInvoice,SupplierInvoiceForm,"Supplier invoices")}
def scope(model,o):
    names={f.name for f in model._meta.fields}
    if o is None:return model.objects.all()
    if "organization" in names:return model.objects.filter(organization=o)
    if "workshop" in names:return model.objects.filter(workshop__organization=o)
    return model.objects.none()

@login_required
def dashboard(request):
    o=org(request); now=timezone.now(); month_start=now.date().replace(day=1)
    inv=SupplierInvoice.objects.filter(organization=o) if o else SupplierInvoice.objects.all(); budgets=FleetBudget.objects.filter(organization=o,fiscal_year=now.year) if o else FleetBudget.objects.filter(fiscal_year=now.year)
    return render(request,"release4/dashboard.html",{"title":"Workshops & Budgets","workshops":scope(Workshop,o).filter(active=True).count(),"active_bookings":scope(BayBooking,o).filter(status__in=["Confirmed","InProgress"]).count(),"invoice_exceptions":inv.filter(status="Exception").count(),"budget_total":budgets.aggregate(v=Sum("amount"))["v"] or 0,"recent_bookings":scope(BayBooking,o).select_related("bay","work_order")[:8],"recent_invoices":inv.select_related("vendor")[:8]})
@login_required
def records(request,kind):
    if kind not in CONFIG:raise PermissionDenied
    model,form,title=CONFIG[kind]
    return render(request,"release4/list.html",{"title":title,"kind":kind,"rows":scope(model,org(request))[:250]})
@login_required
def edit(request,kind,pk=None):
    if kind not in CONFIG:raise PermissionDenied
    if not can(request,"edit" if pk else "create"):raise PermissionDenied
    model,klass,title=CONFIG[kind];o=org(request,write=True);obj=get_object_or_404(scope(model,o),pk=pk) if pk else None;form=klass(request.POST or None,instance=obj)
    if form.is_valid():
        row=form.save(commit=False)
        if hasattr(row,"organization_id") and not row.organization_id:row.organization=o
        row.full_clean();row.save();messages.success(request,f"{title[:-1]} saved.");return redirect("release4_records",kind=kind)
    return render(request,"release4/form.html",{"title":f"{'Edit' if obj else 'New'} {title[:-1]}","kind":kind,"form":form})
@login_required
def approve_invoice(request,pk):
    if request.method!="POST" or not can(request,"approve"):raise PermissionDenied
    invoice=get_object_or_404(SupplierInvoice,organization=org(request,write=True),pk=pk)
    if invoice.status not in {"Matched","Exception"}:raise PermissionDenied("Only matched or reviewed exception invoices can be approved.")
    invoice.status="Approved";invoice.approved_by=request.user;invoice.full_clean();invoice.save(update_fields=["status","approved_by","updated_at"]);messages.success(request,f"Invoice {invoice.invoice_no} approved.");return redirect("release4_records",kind="invoices")

```

### `release4/migrations/0001_initial.py`
```python
# Generated by Django 5.2.19 on 2026-11-18 15:25

import django.core.validators
import django.db.models.deletion
import django.utils.timezone
import uuid
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('fleet', '0015_vehiclecertificate'),
        ('release3', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='ServiceBay',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('code', models.CharField(max_length=30)),
                ('bay_type', models.CharField(choices=[('General', 'General service'), ('Heavy', 'Heavy repair'), ('Inspection', 'Inspection'), ('Tyre', 'Tyre bay'), ('Wash', 'Wash bay')], default='General', max_length=20)),
                ('capacity_tonnes', models.DecimalField(blank=True, decimal_places=1, max_digits=8, null=True, validators=[django.core.validators.MinValueValidator(0)])),
                ('active', models.BooleanField(default=True)),
            ],
        ),
        migrations.CreateModel(
            name='CostCentre',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('code', models.CharField(max_length=30)),
                ('name', models.CharField(max_length=120)),
                ('active', models.BooleanField(default=True)),
                ('department', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='fleet.department')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='cost_centres', to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='FleetBudget',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('fiscal_year', models.PositiveSmallIntegerField()),
                ('category', models.CharField(choices=[('Maintenance', 'Maintenance'), ('Fuel', 'Fuel'), ('Tyres', 'Tyres'), ('Procurement', 'Procurement'), ('Compliance', 'Compliance')], max_length=30)),
                ('amount', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('cost_centre', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='budgets', to='release4.costcentre')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
            ],
        ),
        migrations.CreateModel(
            name='SupplierInvoice',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('invoice_no', models.CharField(max_length=60)),
                ('invoice_date', models.DateField(default=django.utils.timezone.localdate)),
                ('due_date', models.DateField()),
                ('currency', models.CharField(default='UGX', max_length=3)),
                ('subtotal', models.DecimalField(decimal_places=2, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('tax', models.DecimalField(decimal_places=2, default=0, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('status', models.CharField(choices=[('Draft', 'Draft'), ('Matched', 'Matched'), ('Exception', 'Exception'), ('Approved', 'Approved'), ('Paid', 'Paid')], default='Draft', max_length=20)),
                ('approved_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to=settings.AUTH_USER_MODEL)),
                ('cost_centre', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='release4.costcentre')),
                ('goods_receipt', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='invoices', to='release3.goodsreceipt')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='supplier_invoices', to='fleet.organization')),
                ('purchase_order', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='invoices', to='release3.purchaseorder')),
                ('vendor', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.vendor')),
            ],
            options={
                'ordering': ['-invoice_date'],
            },
        ),
        migrations.CreateModel(
            name='TechnicianProfile',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('employee_no', models.CharField(max_length=40)),
                ('primary_skill', models.CharField(choices=[('General', 'General mechanic'), ('Electrical', 'Auto electrical'), ('Tyre', 'Tyre technician'), ('Body', 'Body repair'), ('Inspection', 'Inspector')], max_length=20)),
                ('hourly_rate', models.DecimalField(decimal_places=2, default=0, max_digits=18, validators=[django.core.validators.MinValueValidator(0)])),
                ('active', models.BooleanField(default=True)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.PROTECT, related_name='technician_profile', to=settings.AUTH_USER_MODEL)),
            ],
        ),
        migrations.CreateModel(
            name='BayBooking',
            fields=[
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('starts_at', models.DateTimeField()),
                ('ends_at', models.DateTimeField()),
                ('status', models.CharField(choices=[('Planned', 'Planned'), ('Confirmed', 'Confirmed'), ('InProgress', 'In progress'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')], default='Planned', max_length=20)),
                ('notes', models.CharField(blank=True, max_length=250)),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.organization')),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='bay_bookings', to='fleet.workorder')),
                ('bay', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='bookings', to='release4.servicebay')),
                ('technician', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, to='release4.technicianprofile')),
            ],
            options={
                'ordering': ['-starts_at'],
            },
        ),
        migrations.CreateModel(
            name='Workshop',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('code', models.CharField(max_length=30)),
                ('name', models.CharField(max_length=120)),
                ('active', models.BooleanField(default=True)),
                ('location', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, to='fleet.location')),
                ('organization', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='workshops', to='fleet.organization')),
            ],
            options={
                'ordering': ['code'],
            },
        ),
        migrations.AddField(
            model_name='servicebay',
            name='workshop',
            field=models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='bays', to='release4.workshop'),
        ),
        migrations.AddConstraint(
            model_name='costcentre',
            constraint=models.UniqueConstraint(fields=('organization', 'code'), name='r4_uq_costcentre_org_code'),
        ),
        migrations.AddConstraint(
            model_name='fleetbudget',
            constraint=models.UniqueConstraint(fields=('cost_centre', 'fiscal_year', 'category'), name='r4_uq_budget_period_category'),
        ),
        migrations.AddConstraint(
            model_name='supplierinvoice',
            constraint=models.UniqueConstraint(fields=('organization', 'vendor', 'invoice_no'), name='r4_uq_invoice_vendor_no'),
        ),
        migrations.AddConstraint(
            model_name='technicianprofile',
            constraint=models.UniqueConstraint(fields=('organization', 'employee_no'), name='r4_uq_technician_org_employee'),
        ),
        migrations.AddConstraint(
            model_name='workshop',
            constraint=models.UniqueConstraint(fields=('organization', 'code'), name='r4_uq_workshop_org_code'),
        ),
        migrations.AddConstraint(
            model_name='servicebay',
            constraint=models.UniqueConstraint(fields=('workshop', 'code'), name='r4_uq_bay_workshop_code'),
        ),
    ]

```

### `release4/migrations/0002_workordertechnicianassignment.py`
```python
# Generated by Django 5.2.19 on 2026-11-19 10:20

import django.db.models.deletion
from django.conf import settings
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('fleet', '0015_vehiclecertificate'),
        ('release4', '0001_initial'),
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='WorkOrderTechnicianAssignment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('lead_mechanic', models.BooleanField(default=False)),
                ('active', models.BooleanField(default=True)),
                ('assigned_by', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='mechanic_assignments_made', to=settings.AUTH_USER_MODEL)),
                ('technician', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='work_order_assignments', to='release4.technicianprofile')),
                ('work_order', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='technician_assignments', to='fleet.workorder')),
            ],
            options={
                'ordering': ['-lead_mechanic', 'technician__employee_no'],
                'constraints': [models.UniqueConstraint(fields=('work_order', 'technician'), name='r4_uq_workorder_technician')],
            },
        ),
    ]

```

### `release4/migrations/__init__.py`
```python


```

### `release4/static/release4/release4.css`
```css
.r4-kpis{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-bottom:16px}.r4-kpis .card{padding:16px}.r4-kpis b{display:block;color:#66778a}.r4-kpis strong{display:block;font-size:28px;margin-top:8px;color:#174f80}.r4-links{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}.r4-links a{padding:16px;border:1px solid #cbd5df;border-radius:7px;background:#fff;color:#145f9b;font-weight:600;text-decoration:none}.r4-links a:hover{background:#e6f1fc}.r4-heading{display:flex;justify-content:space-between;align-items:center}.r4-form{max-width:900px;padding:18px}.r4-form p{display:grid;grid-template-columns:220px 1fr;gap:12px;align-items:center}@media(max-width:900px){.r4-kpis,.r4-links{grid-template-columns:1fr 1fr}.r4-form p{grid-template-columns:1fr}}@media(max-width:520px){.r4-kpis,.r4-links{grid-template-columns:1fr}}

```

### `release4/templates/release4/dashboard.html`
```html
{% extends "base.html" %}{% block title %}Workshops & Budgets | ApexFleet{% endblock %}{% block content %}<div class="r4-kpis"><div class="card"><b>Active workshops</b><strong>{{ workshops }}</strong></div><div class="card"><b>Active bay bookings</b><strong>{{ active_bookings }}</strong></div><div class="card"><b>Invoice exceptions</b><strong>{{ invoice_exceptions }}</strong></div><div class="card"><b>Annual budget</b><strong>{{ budget_total|floatformat:1 }}</strong></div></div>{% endblock %}

```

### `release4/templates/release4/form.html`
```html
{% extends "base.html" %}
{% block title %}{{ title }} | ApexFleet{% endblock %}
{% block header_title %}{{ title }}{% endblock %}
{% block content %}
<div class="heading" style="display:flex; justify-content:flex-end; margin-bottom:12px;">
  </div>

<form id="apexfleet-workshop-form" method="post" enctype="multipart/form-data" class="card form-card">
  {% csrf_token %}

  {% if form.non_field_errors %}
    <div class="alert-error">
      {% for err in form.non_field_errors %}{{ err }}<br>{% endfor %}
    </div>
  {% endif %}

  <div class="form-grid">
    {% for field in form %}
      <div class="form-group {% if field.field.widget.input_type == 'textarea' or field.name == 'notes' %}span-2{% endif %}">
        <label for="{{ field.id_for_label }}">
          {{ field.label }}
          {% if field.field.required %}<span class="req">*</span>{% endif %}
        </label>
        {{ field }}
        {% if field.help_text %}
          <small class="help-text">{{ field.help_text }}</small>
        {% endif %}
        {% for error in field.errors %}
          <div class="field-error">{{ error }}</div>
        {% endfor %}
      </div>
    {% endfor %}
  </div>

  <div class="form-actions">
    <a href="{% url 'release4_records' kind %}" class="button secondary">Cancel</a>
  </div>
</form>
{% endblock %}

```

### `release4/templates/release4/list.html`
```html
{% extends "base.html" %}
{% block title %}{{ title }} | ApexFleet{% endblock %}
{% block content %}
<div class="heading" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:16px;">
  
  {% if not request.is_all_orgs %}
    {% endif %}
</div>

<div class="card" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 14px;margin-bottom:14px;">
  <input type="search" id="relLiveSearch" placeholder="Type to search {{ title|lower }} in real time..." style="flex:1 1 240px;height:36px;">
  <select id="relLiveSort" style="height:36px;min-width:170px;">
    <option value="-created">Newest First</option>
    <option value="created">Oldest First</option>
    <option value="alpha_asc">Name (A → Z)</option>
    <option value="alpha_desc">Name (Z → A)</option>
  </select>
</div>

<div class="card tablewrap">
  <table>
    <thead>
      <tr>
        <th>Record</th>
        <th>Created</th>
        <th>Updated</th>
        <th style="text-align:right;">Action</th>
      </tr>
    </thead>
    <tbody id="relLiveBody">
      {% for row in rows %}
        <tr data-label="{{ row|lower }}" data-created="{{ row.created_at|date:'U' }}">
          <td><strong>{{ row }}</strong></td>
          <td>{{ row.created_at|date:"Y-m-d H:i" }}</td>
          <td>{{ row.updated_at|date:"Y-m-d H:i" }}</td>
          <td style="text-align:right;">
            {% if not request.is_all_orgs %}
              <a class="button secondary" style="height:30px;min-height:30px;padding:0 10px;font-size:12px;" href="{% url 'release4_edit' kind row.pk %}">Edit</a>
            {% endif %}
            {% if not request.is_all_orgs and kind == 'invoices' and row.status == 'Matched' %}
              <form method="post" action="{% url 'release4_approve_invoice' row.pk %}" style="display:inline;">{% csrf_token %}<button type="submit" class="button">Approve</button></form>
            {% endif %}
          </td>
        </tr>
      {% empty %}
        <tr><td colspan="4" style="text-align:center;padding:24px;color:#64748b;">No records yet.</td></tr>
      {% endfor %}
    </tbody>
  </table>
</div>
{% endblock %}

```

### `static/css/app.css`
```css
:root {
  --nav: #112846;
  --nav-hover: #1b3b66;
  --nav-active: #e87722;
  --bg: #f1f5f9;
  --card: #ffffff;
  --text: #0f172a;
  --muted: #64748b;
  --border: #e2e8f0;
  --accent: #e87722;
  --accent-hover: #cf6312;
}
* { box-sizing: border-box; }
body { margin: 0; font: 14.5px/1.5 system-ui, -apple-system, sans-serif; color: var(--text); background: var(--bg); }

/* --- Split-Screen Enterprise Login --- */
.login-shell { background: #0f172a; min-height: 100vh; display: grid; place-items: center; padding: 20px; }
.login-wrapper { display: grid; grid-template-columns: 1.1fr 1fr; max-width: 920px; width: 100%; background: var(--card); border-radius: 16px; overflow: hidden; box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.45); }
.login-brand-panel { background: linear-gradient(145deg, #112846 0%, #1d4477 100%); color: #fff; padding: 48px 40px; display: flex; flex-direction: column; justify-content: center; }
.brand-badge { display: inline-block; background: rgba(232, 119, 34, 0.2); color: #ffb074; border: 1px solid rgba(232, 119, 34, 0.4); font-size: 11px; font-weight: 700; letter-spacing: 0.08em; padding: 4px 10px; border-radius: 99px; width: fit-content; margin-bottom: 16px; }
.login-brand-panel h1 { margin: 0 0 12px; font-size: 32px; font-weight: 800; }
.login-brand-panel p { color: #cbd5e1; margin: 0 0 24px; }
.brand-highlights { padding-left: 18px; color: #e2e8f0; display: grid; gap: 10px; margin: 0; }
.login-form-panel { padding: 48px 40px; display: flex; align-items: center; }
.auth-card { width: 100%; }
.auth-card h2 { margin: 0 0 4px; font-size: 24px; }
.auth-sub { color: var(--muted); margin: 0 0 24px; }
.auth-card label { display: block; font-weight: 600; margin: 14px 0 6px; font-size: 13px; }
.password-wrap { position: relative; display: flex; align-items: center; }
.password-wrap input { padding-right: 64px; margin-top: 0; }
.toggle-pw { position: absolute; right: 8px; background: #e2e8f0; color: #334155; padding: 5px 10px; font-size: 12px; border-radius: 5px; }
.alert-error { background: #fef2f2; color: #b91c1c; border: 1px solid #fecaca; padding: 10px 12px; border-radius: 8px; font-size: 13px; margin-bottom: 12px; }
.full-width { width: 100%; margin-top: 20px; padding: 12px; font-size: 15px; }

/* --- Sidebar & Zero-Gap Right-Hand Flyouts --- */
aside { position: fixed; inset: 0 auto 0 0; width: 245px; background: var(--nav); padding: 20px 14px; display: flex; flex-direction: column; gap: 4px; z-index: 100; }
.brand { color: #fff; font-size: 21px; font-weight: 800; padding: 4px 10px 16px; display: flex; align-items: center; gap: 10px; border-bottom: 1px solid rgba(255,255,255,0.08); margin-bottom: 8px; }
.brand-dot { width: 10px; height: 10px; border-radius: 50%; background: var(--accent); display: inline-block; }
.nav-section-label { font-size: 10.5px; font-weight: 700; letter-spacing: 0.08em; color: #94a3b8; padding: 12px 10px 4px; }
aside a, aside summary { color: #e2e8f0; text-decoration: none; padding: 10px 12px; border-radius: 8px; font-weight: 600; display: flex; align-items: center; justify-content: space-between; cursor: pointer; transition: background 0.15s; }
aside a:hover, aside summary:hover { background: var(--nav-hover); color: #fff; }
aside a.active, aside details.has-active > summary { background: rgba(232, 119, 34, 0.18); color: #fff; border-left: 3px solid var(--accent); }
aside details.nav-group { position: relative; }
aside summary { list-style: none; }
aside summary::-webkit-details-marker { display: none; }
aside summary::after { content: "▸"; font-size: 12px; opacity: 0.8; }

.flyout { position: absolute; left: 100%; top: 0; min-width: 215px; background: #163256; border-radius: 0 10px 10px 10px; padding: 8px; box-shadow: 10px 12px 28px rgba(10, 20, 35, 0.35); border: 1px solid rgba(255,255,255,0.12); z-index: 200; }
.flyout-header { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: #94a3b8; padding: 6px 10px; border-bottom: 1px solid rgba(255,255,255,0.08); margin-bottom: 4px; }
.flyout a { padding: 9px 12px; margin: 2px 0; white-space: nowrap; font-weight: 500; }

.nav-footer { margin-top: auto; padding-top: 12px; border-top: 1px solid rgba(255,255,255,0.08); display: flex; flex-direction: column; gap: 10px; }
.user-pill { display: flex; align-items: center; gap: 10px; padding: 6px 8px; color: #fff; }
.avatar { width: 32px; height: 32px; border-radius: 50%; background: var(--accent); display: grid; place-items: center; font-weight: 800; font-size: 14px; }
.user-meta strong { display: block; font-size: 13px; line-height: 1.2; }
.user-meta small { color: #94a3b8; font-size: 11px; }
.btn-signout { width: 100%; background: rgba(255,255,255,0.08); color: #e2e8f0; border: 0; padding: 9px; border-radius: 7px; font-weight: 600; cursor: pointer; }
.btn-signout:hover { background: #dc2626; color: #fff; }

/* --- Top Bar & Main Workspace --- */
.workspace { margin-left: 245px; min-height: 100vh; display: flex; flex-direction: column; }
.topbar { background: var(--card); border-bottom: 1px solid var(--border); padding: 12px 28px; display: flex; align-items: center; justify-content: space-between; position: sticky; top: 0; z-index: 50; }
.topbar-breadcrumb { color: var(--muted); font-size: 13.5px; }
.topbar-breadcrumb strong { color: var(--text); }
.quick-add { position: relative; }
.quick-add summary { list-style: none; cursor: pointer; }
.quick-add summary::-webkit-details-marker { display: none; }
.quick-menu { position: absolute; right: 0; top: calc(100% + 6px); background: var(--card); border: 1px solid var(--border); border-radius: 10px; min-width: 195px; padding: 6px; box-shadow: 0 12px 24px rgba(15, 23, 42, 0.12); z-index: 120; }
.quick-menu a { display: block; padding: 9px 12px; color: var(--text); text-decoration: none; border-radius: 6px; font-weight: 600; font-size: 13.5px; }
.quick-menu a:hover { background: var(--bg); color: var(--accent); }

main { padding: 24px 28px; max-width: 1440px; width: 100%; }
.cards { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin: 18px 0; }
.cards article, .card { background: var(--card); border-radius: 12px; padding: 20px; border: 1px solid var(--border); box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04); }
.cards b { font-size: 28px; display: block; margin-top: 4px; }
.cards span { color: var(--muted); font-size: 13px; font-weight: 600; }
.danger { border-left: 4px solid #dc2626; }
.heading { display: flex; align-items: center; justify-content: space-between; margin-bottom: 16px; gap: 12px; flex-wrap: wrap; }
.heading h1 { margin: 0; font-size: 22px; }
.action-group { display: flex; gap: 8px; flex-wrap: wrap; }
.button, button { background: var(--accent); color: #fff; border: 0; border-radius: 8px; padding: 9px 15px; text-decoration: none; font-weight: 600; font-size: 13.5px; cursor: pointer; display: inline-flex; align-items: center; }
.button:hover, button:hover { background: var(--accent-hover); }
.secondary { background: #334155; }
.secondary:hover { background: #1e293b; }
table { width: 100%; border-collapse: collapse; }
th { font-size: 12px; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); background: #f8fafc; }
th, td { text-align: left; padding: 12px 14px; border-bottom: 1px solid var(--border); }
.form { max-width: 760px; }
.form label { display: block; margin: 12px 0; font-weight: 600; }
.form-control, input, select, textarea { display: block; width: 100%; padding: 10px 12px; margin-top: 5px; border: 1px solid #cbd5e1; border-radius: 8px; font: inherit; }
#menu { display: none; }
.message { background: #dcfce7; color: #166534; border: 1px solid #bbf7d0; padding: 12px 16px; border-radius: 8px; margin-bottom: 16px; font-weight: 500; }
.grid2 { display: grid; grid-template-columns: 2fr 1fr; gap: 16px; }
.tag { background: #e2e8f0; color: #334155; padding: 4px 10px; border-radius: 99px; font-size: 12px; font-weight: 600; }

@media (max-width: 900px) {
  .grid2, .login-wrapper { grid-template-columns: 1fr; }
  .login-brand-panel { padding: 32px 28px; }
}
@media (max-width: 800px) {
  aside { transform: translateX(-100%); transition: .2s; z-index: 150; }
  aside.open { transform: none; }
  .workspace { margin-left: 0; }
  main { padding: 16px; }
  .cards { grid-template-columns: 1fr 1fr; }
  #menu { display: inline-flex; background: var(--nav); }
  .tablewrap { overflow-x: auto; }
  .flyout { position: static; box-shadow: none; border: 0; padding: 4px 0 4px 12px; background: transparent; }
  .flyout-header { display: none; }
}
@media (max-width: 440px) {
  .cards { grid-template-columns: 1fr; }
}

/* --- Search, Filter & Sort Toolbar --- */
.filter-bar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; padding: 14px 16px; margin-bottom: 16px; }
.filter-search { flex: 1 1 260px; }
.filter-search input { margin-top: 0; }
.filter-select { flex: 0 1 190px; }
.filter-select select { margin-top: 0; }
.filter-actions { display: flex; gap: 8px; }

/* --- Clean 2-Column Form Layout --- */
.form-card { max-width: 920px; }
.form-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px 20px; }
.form-field { display: flex; flex-direction: column; }
.form-field.span-2, .form-field:has(textarea) { grid-column: 1 / -1; }
.form-field label { font-weight: 600; font-size: 13px; color: #334155; margin-bottom: 4px; }
.form-field input, .form-field select, .form-field textarea { margin-top: 0; background: #f8fafc; transition: border-color 0.15s, background 0.15s; }
.form-field input:focus, .form-field select:focus, .form-field textarea:focus { background: #fff; border-color: var(--accent); outline: none; box-shadow: 0 0 0 3px rgba(232, 119, 34, 0.14); }
.help-text { color: var(--muted); font-size: 12px; margin-top: 4px; }
.field-error { color: #dc2626; font-size: 12px; font-weight: 600; margin-top: 4px; }
.form-footer { margin-top: 24px; padding-top: 16px; border-top: 1px solid var(--border); display: flex; gap: 10px; }

/* --- Status Pills & Table Links --- */
.status-pill { display: inline-block; padding: 3px 10px; border-radius: 99px; font-size: 12px; font-weight: 700; background: #e2e8f0; color: #334155; }
.status-active, .status-completed, .status-verified, .status-confirmed, .status-pass { background: #dcfce7; color: #166534; }
.status-unsafe, .status-critical, .status-overdue, .status-rejected, .status-fail { background: #fee2e2; color: #991b1b; }
.status-maintenance, .status-inprogress, .status-open, .status-major, .status-duesoon { background: #fef3c7; color: #92400e; }
.table-link { color: var(--accent); font-weight: 700; text-decoration: none; padding: 5px 10px; border-radius: 6px; border: 1px solid rgba(232, 119, 34, 0.3); }
.table-link:hover { background: var(--accent); color: #fff; }

@media (max-width: 700px) {
  .form-grid { grid-template-columns: 1fr; }
}

/* --- Filter Bar & Polished 2-Column Form Grid --- */
.filter-bar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; padding: 14px 18px; margin-bottom: 16px; }
.filter-search { flex: 1 1 240px; margin-top: 0 !important; }
.filter-select { width: auto !important; min-width: 170px; margin-top: 0 !important; background: #fff; }

.form-card { max-width: 960px; padding: 28px; }
.form-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 18px 22px; }
.form-group { display: flex; flex-direction: column; }
.form-group.span-2 { grid-column: span 2; }
.form-group label { font-size: 13px; font-weight: 700; color: #334155; margin: 0 0 6px; }
.form-group .req { color: #dc2626; margin-left: 2px; }
.form-group input, .form-group select, .form-group textarea {
  width: 100%; padding: 10px 12px; margin-top: 0;
  border: 1px solid #cbd5e1; border-radius: 8px;
  background: #f8fafc; color: var(--text); transition: border-color 0.15s, background 0.15s, box-shadow 0.15s;
}
.form-group input:focus, .form-group select:focus, .form-group textarea:focus {
  outline: none; background: #fff; border-color: var(--accent);
  box-shadow: 0 0 0 3px rgba(232, 119, 34, 0.15);
}
.form-group input[type="checkbox"] { width: 18px; height: 18px; margin-top: 4px; }
.help-text { color: var(--muted); font-size: 12px; margin-top: 4px; }
.field-error { color: #dc2626; font-size: 12.5px; font-weight: 600; margin-top: 4px; }
.form-actions { margin-top: 24px; padding-top: 18px; border-top: 1px solid var(--border); display: flex; gap: 10px; }
.link-btn { color: var(--accent); font-weight: 700; text-decoration: none; }
.link-btn:hover { text-decoration: underline; }

@media (max-width: 700px) {
  .form-grid { grid-template-columns: 1fr; }
  .form-group.span-2 { grid-column: span 1; }
}

/* --- Compact Symbol Buttons --- */
.btn-symbol {
  width: 38px;
  height: 38px;
  padding: 0 !important;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  line-height: 1;
  border-radius: 8px;
}
.action-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 6px;
  background: #f1f5f9;
  color: #1e293b;
  text-decoration: none;
  font-size: 15px;
  transition: background 0.15s, color 0.15s;
}
.action-icon:hover {
  background: var(--accent);
  color: #fff;
}

/* --- Crisp SVG Icon Buttons & Circular Quick-Add --- */
.btn-quick-circle {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: var(--accent);
  color: #fff;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  box-shadow: 0 2px 8px rgba(232, 119, 34, 0.35);
  transition: transform 0.15s ease, background 0.15s ease;
}
.btn-quick-circle:hover {
  background: var(--accent-hover);
  transform: scale(1.06);
}
.btn-symbol {
  width: 38px;
  height: 38px;
  padding: 0 !important;
  border-radius: 9px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.12s ease, box-shadow 0.12s ease;
}
.btn-symbol:hover {
  transform: translateY(-1px);
  box-shadow: 0 4px 10px rgba(15, 23, 42, 0.12);
}
.action-icon {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: #f1f5f9;
  color: #334155;
  border: 1px solid #e2e8f0;
  transition: all 0.15s ease;
}
.action-icon:hover {
  background: var(--accent);
  border-color: var(--accent);
  color: #fff;
}

/* --- Sidebar Org Badge & Quick-Add Menu Header --- */
.org-badge {
  background: rgba(232, 119, 34, 0.16);
  color: #fdba74;
  border: 1px solid rgba(232, 119, 34, 0.35);
  border-radius: 8px;
  padding: 7px 10px;
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 4px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.quick-add summary {
  list-style: none;
}
.quick-add summary::-webkit-details-marker {
  display: none;
}
.quick-menu-title {
  font-size: 11px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--muted);
  padding: 6px 12px 4px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 4px;
}

/* --- Text-Based Quick Action Pill Button --- */
.btn-quick-action {
  background: var(--accent);
  color: #fff;
  padding: 9px 16px;
  border-radius: 8px;
  font-weight: 700;
  font-size: 13.5px;
  white-space: nowrap;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  box-shadow: 0 2px 6px rgba(232, 119, 34, 0.28);
  transition: background 0.15s ease;
}
.btn-quick-action:hover {
  background: var(--accent-hover);
}

/* --- Clickable Table Rows & Printable Detail Sheet --- */
.row-link { color: var(--text); text-decoration: none; }
.row-link:hover { color: var(--accent); text-decoration: underline; }

.print-sheet { max-width: 980px; padding: 28px; }
.print-header { display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 2px solid #112846; padding-bottom: 14px; margin-bottom: 20px; }
.detail-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px 24px; }
.detail-item { border-bottom: 1px solid var(--border); padding-bottom: 8px; }
.detail-label { display: block; font-size: 11.5px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.04em; color: var(--muted); }
.detail-value { display: block; font-size: 14.5px; font-weight: 600; color: var(--text); margin-top: 2px; }

@media print {
  aside, .topbar, .no-print { display: none !important; }
  .workspace { margin-left: 0 !important; }
  main { padding: 0 !important; max-width: 100% !important; }
  .print-sheet { box-shadow: none !important; border: 0 !important; padding: 0 !important; }
  body { background: #fff !important; }
}
.progress-box { background:#f8fafc; border:1px solid var(--border); border-radius:10px; padding:16px; margin-bottom:20px; }
.progress-steps { display:flex; gap:8px; flex-wrap:wrap; margin-bottom:14px; }
.step-pill { padding:6px 12px; border-radius:99px; font-size:12.5px; font-weight:700; display:inline-flex; align-items:center; gap:6px; background:#e2e8f0; color:#64748b; }
.step-pill.done { background:#dcfce7; color:#166534; }
.step-pill.current { background:#112846; color:#fff; }
.step-num { width:18px; height:18px; border-radius:50%; background:rgba(255,255,255,0.22); display:inline-grid; place-items:center; font-size:11px; }
.status-controls { display:flex; gap:10px; align-items:center; flex-wrap:wrap; padding-top:12px; border-top:1px solid var(--border); }

/* --- Color-Coded Status Badges --- */
.badge-green  { background: #dcfce7 !important; color: #166534 !important; border: 1px solid #bbf7d0; }
.badge-blue   { background: #dbeafe !important; color: #1e40af !important; border: 1px solid #bfdbfe; }
.badge-amber  { background: #fef3c7 !important; color: #92400e !important; border: 1px solid #fde68a; }
.badge-red    { background: #fee2e2 !important; color: #991b1b !important; border: 1px solid #fecaca; }
.badge-purple { background: #f3e8ff !important; color: #6b21a8 !important; border: 1px solid #e9d5ff; }
.badge-gray   { background: #e2e8f0 !important; color: #334155 !important; border: 1px solid #cbd5e1; }

/* --- Admin-Only Sidebar Organization Switcher --- */
.org-switcher { background: rgba(255,255,255,0.06); border: 1px solid rgba(255,255,255,0.12); border-radius: 8px; padding: 8px 10px; margin-bottom: 6px; }
.org-select { width: 100%; padding: 6px 8px !important; margin-top: 0 !important; background: #163256; color: #fff; border: 1px solid rgba(232,119,34,0.5); border-radius: 6px; font-size: 12.5px; font-weight: 700; cursor: pointer; }

/* --- Sleek Topbar Organization Pill --- */
.topbar-breadcrumb { display: flex; align-items: center; gap: 10px; font-size: 14px; }
.topbar-org-pill {
  display: inline-flex; align-items: center; gap: 7px;
  background: #f1f5f9; color: #112846; border: 1px solid #cbd5e1;
  padding: 5px 12px; border-radius: 99px; font-weight: 700; font-size: 13px;
}
.topbar-org-pill svg { color: var(--accent); flex-shrink: 0; }
.crumb-sep { color: #94a3b8; font-weight: 400; }
.form-group input:disabled, .form-group select:disabled {
  background: #e2e8f0 !important;
  color: #64748b !important;
  cursor: not-allowed;
  border-color: #cbd5e1;
}

/* --- Executive Document Sheet & A4 Print Styling --- */
.doc-letterhead {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 20px;
  padding-bottom: 18px;
  margin-bottom: 22px;
  border-bottom: 2px solid #112846;
}
.doc-logo-row {
  display: flex;
  align-items: center;
  gap: 12px;
}
.doc-accent-bar {
  width: 6px;
  height: 44px;
  border-radius: 4px;
  background: var(--accent);
  display: inline-block;
}
.doc-app-name {
  font-size: 24px;
  font-weight: 900;
  letter-spacing: -0.02em;
  color: #112846;
  line-height: 1.1;
}
.doc-org-name {
  font-size: 13.5px;
  font-weight: 700;
  color: #475569;
  margin-top: 2px;
}
.doc-subtitle {
  margin-top: 10px;
  font-size: 11px;
  font-weight: 700;
  letter-spacing: 0.08em;
  color: var(--accent);
}
.doc-meta-box {
  text-align: right;
  background: #f8fafc;
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px 14px;
  min-width: 220px;
}
.doc-ref {
  font-size: 14px;
  font-weight: 800;
  color: #0f172a;
}
.doc-timestamp {
  font-size: 11.5px;
  color: var(--muted);
  line-height: 1.4;
}
.doc-section-title {
  font-size: 12px;
  font-weight: 800;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: #112846;
  background: #f1f5f9;
  padding: 8px 12px;
  border-left: 3px solid var(--accent);
  border-radius: 4px;
  margin: 22px 0 14px;
}
.doc-table th {
  background: #112846 !important;
  color: #fff !important;
  font-size: 11.5px;
}
.doc-signatures {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 28px;
  margin-top: 42px;
  padding-top: 16px;
  break-inside: avoid;
}
.sig-box {
  display: flex;
  flex-direction: column;
}
.sig-line {
  border-bottom: 1.5px solid #334155;
  height: 36px;
  margin-bottom: 6px;
}
.sig-box strong {
  font-size: 12px;
  color: #0f172a;
}
.sig-box small {
  font-size: 11px;
  color: var(--muted);
}

@page {
  size: A4 portrait;
  margin: 14mm;
}

@media print {
  * {
    -webkit-print-color-adjust: exact !important;
    print-color-adjust: exact !important;
  }
  aside, .topbar, .no-print, .message {
    display: none !important;
  }
  .workspace {
    margin-left: 0 !important;
  }
  main {
    padding: 0 !important;
    max-width: 100% !important;
  }
  body {
    background: #fff !important;
    font-size: 12.5px !important;
  }
  .print-sheet {
    box-shadow: none !important;
    border: 0 !important;
    padding: 0 !important;
    max-width: 100% !important;
  }
  .detail-grid {
    gap: 10px 18px !important;
  }
  .detail-item, tr, .doc-letterhead, .doc-signatures {
    break-inside: avoid;
  }
}

/* --- Topbar Global Search & Fleet-Pro Dashboard Widgets --- */
.topbar-search { flex: 0 1 320px; margin-left: auto; margin-right: 12px; }
.topbar-search input {
  width: 100%; margin-top: 0 !important; padding: 7px 12px;
  border-radius: 8px; border: 1px solid #cbd5e1; background: #f8fafc; font-size: 13px;
}
.topbar-search input:focus { background: #fff; border-color: var(--accent); outline: none; }

.pro-kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(215px, 1fr)); gap: 16px; margin-bottom: 20px; }
.pro-kpi-card {
  background: #fff; border: 1px solid var(--border); border-radius: 10px;
  padding: 16px 18px; text-decoration: none; color: var(--text);
  border-top: 3px solid #112846; box-shadow: 0 1px 3px rgba(15,23,42,0.04);
  transition: transform 0.12s ease, box-shadow 0.12s ease;
}
.pro-kpi-card:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(15,23,42,0.08); }
.pro-kpi-card.accent-navy   { border-top-color: #112846; }
.pro-kpi-card.accent-orange { border-top-color: #e87722; }
.pro-kpi-card.accent-blue   { border-top-color: #2563eb; }
.pro-kpi-card.accent-green  { border-top-color: #16a34a; }
.pro-kpi-top { display: flex; justify-content: space-between; align-items: center; }
.pro-kpi-title { font-size: 13.5px; font-weight: 700; color: #334155; }
.pro-kpi-num { font-size: 32px; font-weight: 800; color: #0f172a; margin: 6px 0 8px; line-height: 1.1; }
.pro-kpi-split { font-size: 12px; font-weight: 700; display: flex; gap: 8px; align-items: center; }
.split-div { color: #cbd5e1; }
.txt-red { color: #dc2626; }
.txt-amber { color: #d97706; }
.txt-green { color: #16a34a; }

.pro-dash-cols { display: grid; grid-template-columns: 1.15fr 1fr; gap: 18px; align-items: start; }
@media (max-width: 960px) { .pro-dash-cols { grid-template-columns: 1fr; } .topbar-search { display: none; } }

.status-dot { width: 9px; height: 9px; border-radius: 50%; display: inline-block; margin-right: 6px; }
.dot-red { background: #dc2626; }
.dot-amber { background: #f59e0b; }

.btn-issue-wo {
  background: #3b82f6; color: #fff; padding: 5px 12px; border-radius: 6px;
  font-size: 12px; font-weight: 700; text-decoration: none; display: inline-block;
}
.btn-issue-wo:hover { background: #2563eb; }

.pro-donut-pair { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.donut-wrap { display: flex; flex-direction: column; align-items: center; gap: 12px; }
.donut-ring {
  width: 112px; height: 112px; border-radius: 50%;
  display: grid; place-items: center;
}
.donut-hole {
  width: 74px; height: 74px; border-radius: 50%; background: #fff;
  display: grid; place-items: center; font-size: 22px; font-weight: 800; color: #0f172a;
}
.donut-legend { font-size: 12.5px; font-weight: 600; color: #475569; display: flex; flex-direction: column; gap: 4px; width: 100%; }
.leg-box { width: 10px; height: 10px; border-radius: 2px; display: inline-block; margin-right: 6px; }

.bar-chart { display: grid; grid-template-columns: repeat(6, 1fr); gap: 12px; align-items: end; height: 165px; padding-top: 18px; border-bottom: 1px solid var(--border); }
.bar-col { display: flex; flex-direction: column; align-items: center; height: 100%; justify-content: flex-end; }
.bar-val { font-size: 10.5px; font-weight: 700; color: var(--muted); margin-bottom: 4px; }
.bar-track { width: 28px; height: 110px; display: flex; align-items: flex-end; justify-content: center; }
.bar-fill { width: 100%; background: #f59e0b; border-radius: 4px 4px 0 0; transition: height 0.3s ease; }
.bar-lbl { font-size: 11.5px; font-weight: 700; color: #475569; margin-top: 6px; }

/* --- Red for Failures/Warnings, Green for Success --- */
.message.msg-red {
  background: #fee2e2 !important;
  color: #991b1b !important;
  border: 1px solid #fecaca !important;
  border-left: 4px solid #dc2626 !important;
}
.message.msg-green {
  background: #dcfce7 !important;
  color: #166534 !important;
  border: 1px solid #bbf7d0 !important;
  border-left: 4px solid #16a34a !important;
}

/* ====================================================================
   ApexFleet Elegant UI Refresh 2026
   Visual-only layer: no model, URL, permission or workflow changes.
   ==================================================================== */
:root{
  --af-navy:#0b172a;--af-navy-2:#12233d;--af-orange:#f47b20;--af-orange-2:#d85d0a;
  --af-bg:#f4f7fb;--af-surface:#fff;--af-text:#162033;--af-muted:#667085;
  --af-line:#e5eaf1;--af-shadow:0 12px 32px rgba(16,24,40,.08);
  --af-radius:16px;--af-focus:0 0 0 3px rgba(244,123,32,.22)
}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:radial-gradient(circle at 100% 0,rgba(244,123,32,.07),transparent 28%),var(--af-bg);color:var(--af-text);font-family:Inter,"Segoe UI",Roboto,Arial,sans-serif;-webkit-font-smoothing:antialiased}
a{transition:color .16s ease,background .16s ease,border-color .16s ease,transform .16s ease}
.skip-link{position:fixed;left:16px;top:-60px;z-index:3000;background:var(--af-orange);color:#fff;padding:10px 14px;border-radius:10px;font-weight:800}.skip-link:focus{top:12px}
#nav{background:linear-gradient(180deg,#0a1425 0%,#101f36 58%,#0b172a 100%);border-right:1px solid rgba(255,255,255,.06);box-shadow:12px 0 38px rgba(15,23,42,.12)}
.brand{padding:6px 4px 18px!important}.brand-mark{width:40px;height:40px;border-radius:12px;background:linear-gradient(145deg,#ff9a43,#e8610b);display:inline-flex;align-items:center;justify-content:center;flex:none;box-shadow:0 8px 20px rgba(244,123,32,.28)}
.brand-title{font-size:19px;font-weight:850;letter-spacing:-.03em;color:#fff;display:block}.brand-subtitle{font-size:10px;font-weight:800;color:#9db0c8;letter-spacing:.14em}
#nav a,#nav summary{border-radius:10px}.nav-footer{border-top:1px solid rgba(255,255,255,.08)}
.workspace{min-width:0}.topbar{height:72px;background:rgba(255,255,255,.88);backdrop-filter:blur(14px);border-bottom:1px solid rgba(214,221,232,.9);box-shadow:0 5px 18px rgba(16,24,40,.04);position:sticky;top:0;z-index:80}
.topbar-breadcrumb strong{letter-spacing:-.01em}.topbar-org-pill{background:#fff7ed;color:#9a4410;border:1px solid #fed7aa}
.btn-icon,.theme-toggle{border:1px solid var(--af-line);background:#fff;color:#344054;border-radius:10px;min-height:40px;padding:0 13px;font-weight:750;cursor:pointer}.btn-icon:hover,.theme-toggle:hover{border-color:#f7b27e;background:#fff8f2;color:#9a4410}.theme-toggle{width:40px;padding:0;display:inline-grid;place-items:center;font-size:17px}
main{max-width:1560px;margin:0 auto;padding:28px 32px 48px}
.card,.panel,.table-wrap,.stat-card,.kpi-card,.page-card{border:1px solid var(--af-line)!important;border-radius:var(--af-radius)!important;background:rgba(255,255,255,.96)!important;box-shadow:var(--af-shadow)!important}
.card:hover,.stat-card:hover,.kpi-card:hover{transform:translateY(-2px);box-shadow:0 18px 38px rgba(16,24,40,.11)!important}
.page-header h1,h1,h2,h3{letter-spacing:-.025em;color:#13213a}.muted,small{color:var(--af-muted)}
.button,.btn,.btn-quick-action,button[type="submit"]{border-radius:10px!important;min-height:40px;font-weight:780;letter-spacing:-.005em;box-shadow:none}.button:not(.secondary),.btn-primary,.btn-quick-action,button[type="submit"]{background:linear-gradient(135deg,var(--af-orange),var(--af-orange-2))!important;border-color:transparent!important;color:#fff!important}.button:not(.secondary):hover,.btn-primary:hover,.btn-quick-action:hover,button[type="submit"]:hover{transform:translateY(-1px);box-shadow:0 8px 18px rgba(216,93,10,.24)!important}.button.secondary{background:#fff!important;border:1px solid var(--af-line)!important;color:#344054!important}.button.secondary:hover{border-color:#f3a46c!important;background:#fff8f2!important;color:#9a4410!important}
input,select,textarea{border:1px solid #d5dce7!important;border-radius:10px!important;background:#fff!important;color:#172033!important;min-height:42px;transition:border-color .15s,box-shadow .15s}textarea{min-height:110px}input:hover,select:hover,textarea:hover{border-color:#aeb8c7!important}input:focus,select:focus,textarea:focus,button:focus-visible,a:focus-visible,summary:focus-visible{outline:none!important;border-color:var(--af-orange)!important;box-shadow:var(--af-focus)!important}
label{font-weight:750;color:#344054}form p{margin-bottom:16px}
table{border-collapse:separate;border-spacing:0;width:100%}thead th{background:#f8fafc;color:#475467;font-size:11px;text-transform:uppercase;letter-spacing:.065em;border-bottom:1px solid var(--af-line);padding:13px 15px}tbody td{padding:14px 15px;border-bottom:1px solid #edf1f5}tbody tr:last-child td{border-bottom:0}tbody tr:hover td{background:#fffaf5}.row-link{color:#182b49}.row-link:hover{color:#c95009}.table-wrap{overflow:auto}
.tag{border-radius:999px!important;padding:5px 10px!important;font-size:11px!important;font-weight:800!important;letter-spacing:.015em}.message{border-radius:12px;padding:13px 16px;box-shadow:0 8px 22px rgba(16,24,40,.06);animation:af-in .25s ease both}.msg-green{border-left:4px solid #16a34a}.msg-red{border-left:4px solid #dc2626}
.quick-menu{border:1px solid var(--af-line);border-radius:14px;box-shadow:0 18px 45px rgba(16,24,40,.16);overflow:hidden}.quick-menu a{padding:10px 14px}.quick-menu a:hover{background:#fff7ed;color:#a4430b}
.empty-state{padding:48px 24px;text-align:center;color:var(--af-muted)}
.nav-scrim{display:none}.mobile-brand{display:none}
@keyframes af-in{from{opacity:0;transform:translateY(-5px)}to{opacity:1;transform:none}}
@media(max-width:1000px){main{padding:22px 20px 40px}.topbar{padding-left:18px;padding-right:18px}.topbar-breadcrumb .crumb-sep,.topbar-breadcrumb strong{display:none}}
@media(max-width:800px){#nav{width:min(86vw,320px);z-index:120}.nav-scrim{position:fixed;inset:0;background:rgba(7,15,28,.56);backdrop-filter:blur(2px);z-index:110}.nav-scrim.show{display:block}.topbar{height:64px}.mobile-brand{display:inline;font-weight:850;color:#17233a}.topbar-org-pill{display:none}main{padding:18px 14px 36px}.page-header{gap:12px}.page-header,.toolbar{align-items:flex-start;flex-direction:column}.table-wrap{border-radius:13px!important}.theme-toggle{margin-left:auto}}
@media(max-width:520px){.topbar-actions .btn-quick-action{font-size:0;width:40px;padding:0!important}.topbar-actions .btn-quick-action:after{content:"+";font-size:22px}.card,.panel{border-radius:13px!important}h1{font-size:1.6rem}}
html[data-theme="dark"]{--af-bg:#0b1220;--af-surface:#111c2e;--af-text:#e7edf7;--af-muted:#9cabc1;--af-line:#243248;--af-shadow:0 14px 36px rgba(0,0,0,.24)}
html[data-theme="dark"] body{background:radial-gradient(circle at 100% 0,rgba(244,123,32,.08),transparent 30%),var(--af-bg);color:var(--af-text)}
html[data-theme="dark"] .topbar,html[data-theme="dark"] .card,html[data-theme="dark"] .panel,html[data-theme="dark"] .table-wrap,html[data-theme="dark"] .stat-card,html[data-theme="dark"] .kpi-card,html[data-theme="dark"] .page-card{background:#111c2e!important;border-color:#243248!important}
html[data-theme="dark"] h1,html[data-theme="dark"] h2,html[data-theme="dark"] h3,html[data-theme="dark"] .page-header h1{color:#eef4ff}html[data-theme="dark"] .btn-icon,html[data-theme="dark"] .theme-toggle,html[data-theme="dark"] input,html[data-theme="dark"] select,html[data-theme="dark"] textarea,html[data-theme="dark"] .button.secondary{background:#16243a!important;color:#e4ebf5!important;border-color:#31415a!important}html[data-theme="dark"] thead th{background:#16243a;color:#b5c2d5}html[data-theme="dark"] tbody td{border-color:#243248}html[data-theme="dark"] tbody tr:hover td{background:#17243a}html[data-theme="dark"] .row-link{color:#e7edf7}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{scroll-behavior:auto!important;transition:none!important;animation:none!important}}

/* =====================================================================
   ApexFleet Fleet Operations Pro Theme
   Default: light enterprise operations UI. Orange is reserved for alerts.
   ===================================================================== */
:root {
  --accent: #175cd3;
  --accent-hover: #1849a9;
  --primary: #175cd3;
  --primary-hover: #1849a9;
  --bg: #f5f7fa;
  --surface: #ffffff;
  --surface-subtle: #f8fafc;
  --text: #101828;
  --muted: #667085;
  --border: #e4e7ec;
  --sidebar: #ffffff;
  --sidebar-text: #344054;
  --success: #067647;
  --warning: #b54708;
  --danger: #b42318;
  --info: #026aa2;
  --radius: 12px;
  --control-radius: 8px;
  --shadow-sm: 0 1px 2px rgba(16,24,40,.05);
  --shadow-md: 0 4px 12px rgba(16,24,40,.06);
  --focus: 0 0 0 3px rgba(23,92,211,.18);
  --sidebar-width: 260px;
  --topbar-height: 64px;
}
html, body { background: var(--bg) !important; color: var(--text); }
body { font-family: Inter, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif; }
#nav {
  width: var(--sidebar-width);
  background: var(--sidebar) !important;
  border-right: 1px solid var(--border) !important;
  box-shadow: none !important;
  color: var(--sidebar-text);
}
.brand { border-bottom: 1px solid var(--border) !important; padding: 8px 4px 18px !important; }
.brand-mark {
  width: 38px; height: 38px; border-radius: 10px;
  background: #175cd3 !important; box-shadow: none !important;
}
.brand-title { color: #101828 !important; font-size: 19px; }
.brand-subtitle { color: #667085 !important; letter-spacing: .12em; }
#nav a, #nav summary { color: #344054 !important; border-radius: 8px !important; font-weight: 650; }
#nav a:hover, #nav summary:hover { background: #f2f4f7 !important; color: #101828 !important; }
#nav a.active, #nav .has-active > summary {
  background: #eff4ff !important; color: #1849a9 !important;
  box-shadow: inset 3px 0 0 #175cd3;
}
#nav svg { color: currentColor; }
.org-badge { background: #eff4ff !important; color: #1849a9 !important; border-color: #c7d7fe !important; }
.org-select { background: #fff !important; color: #344054 !important; border: 1px solid #d0d5dd !important; }
.org-switcher label { color: #667085 !important; }
.nav-footer { border-top: 1px solid var(--border) !important; background: #fcfcfd; }
.user-pill strong { color: #101828 !important; }.user-pill small { color: #667085 !important; }
.avatar { background: #eff4ff !important; color: #1849a9 !important; }
.btn-signout { color: #475467 !important; border-color: #d0d5dd !important; background: #fff !important; }
.btn-signout:hover { color: #b42318 !important; border-color: #fda29b !important; background: #fff5f4 !important; }
.workspace { margin-left: var(--sidebar-width); background: var(--bg) !important; }
.topbar {
  height: var(--topbar-height); background: rgba(255,255,255,.96) !important;
  border-bottom: 1px solid var(--border) !important; box-shadow: none !important;
  backdrop-filter: blur(10px);
}
.topbar-org-pill { background: #f2f4f7 !important; color: #475467 !important; border-color: #e4e7ec !important; }
.topbar-breadcrumb strong { color: #344054; }
main { max-width: 1600px; padding: 24px 28px 44px; }
.card, .panel, .table-wrap, .stat-card, .kpi-card, .page-card {
  background: #fff !important; border: 1px solid var(--border) !important;
  border-radius: var(--radius) !important; box-shadow: var(--shadow-sm) !important;
}
.card:hover, .stat-card:hover, .kpi-card:hover { transform: none !important; box-shadow: var(--shadow-md) !important; }
h1, h2, h3, .page-header h1 { color: #101828 !important; letter-spacing: -.025em; }
.page-header h1 { font-size: 28px; }.page-header p, .muted { color: #667085 !important; }
.button, .btn, .btn-quick-action, button[type="submit"] {
  min-height: 40px; border-radius: var(--control-radius) !important;
  font-weight: 700; box-shadow: var(--shadow-sm) !important;
}
.button:not(.secondary), .btn-primary, .btn-quick-action, button[type="submit"] {
  background: #175cd3 !important; border: 1px solid #175cd3 !important; color: #fff !important;
}
.button:not(.secondary):hover, .btn-primary:hover, .btn-quick-action:hover, button[type="submit"]:hover {
  background: #1849a9 !important; border-color: #1849a9 !important; transform: none !important;
  box-shadow: 0 2px 5px rgba(16,24,40,.12) !important;
}
.button.secondary { background: #fff !important; color: #344054 !important; border: 1px solid #d0d5dd !important; }
.button.secondary:hover { background: #f9fafb !important; border-color: #98a2b3 !important; color: #101828 !important; }
.btn-danger, .button.danger { background: #b42318 !important; border-color: #b42318 !important; color: #fff !important; }
.btn-icon, .theme-toggle { border-radius: 8px !important; border-color: #d0d5dd !important; color: #344054 !important; background: #fff !important; }
.btn-icon:hover, .theme-toggle:hover { background: #f9fafb !important; border-color: #98a2b3 !important; color: #101828 !important; }
input, select, textarea {
  min-height: 40px; border: 1px solid #d0d5dd !important; border-radius: 8px !important;
  background: #fff !important; color: #101828 !important; box-shadow: 0 1px 2px rgba(16,24,40,.05);
}
input:focus, select:focus, textarea:focus, button:focus-visible, a:focus-visible, summary:focus-visible {
  border-color: #175cd3 !important; box-shadow: var(--focus) !important; outline: none !important;
}
label { color: #344054 !important; font-weight: 650; }
.table-wrap { overflow: auto; }
table { font-size: 13.5px; }
thead th {
  position: sticky; top: 0; z-index: 2; background: #f9fafb !important;
  color: #475467 !important; border-bottom: 1px solid var(--border) !important;
  font-size: 11px; letter-spacing: .06em; text-transform: uppercase; padding: 12px 14px;
}
tbody td { color: #344054; padding: 13px 14px; border-bottom: 1px solid #f0f2f5 !important; }
tbody tr:hover td { background: #f9fafb !important; }
.row-link { color: #1849a9 !important; }.row-link:hover { color: #175cd3 !important; text-decoration: underline; }
.action-icon { background: #fff !important; color: #475467 !important; border-color: #d0d5dd !important; }
.action-icon:hover { background: #eff4ff !important; color: #1849a9 !important; border-color: #b2ccff !important; }
.tag { border-radius: 999px !important; padding: 4px 9px !important; border: 1px solid transparent; font-weight: 750 !important; }
.tag-green, .badge-success, .status-completed, .status-available, .status-verified { background: #ecfdf3 !important; color: #067647 !important; border-color: #abefc6 !important; }
.tag-red, .badge-danger, .status-unsafe, .status-critical, .status-cancelled { background: #fef3f2 !important; color: #b42318 !important; border-color: #fecdca !important; }
.tag-orange, .badge-warning, .status-pendingapproval, .status-overdue { background: #fffaeb !important; color: #b54708 !important; border-color: #fedf89 !important; }
.tag-blue, .badge-info, .status-open, .status-inprogress, .status-confirmed, .status-dispatched { background: #eff8ff !important; color: #026aa2 !important; border-color: #b9e6fe !important; }
.message { border-radius: 10px !important; box-shadow: none !important; }
.msg-green { background: #ecfdf3 !important; color: #067647 !important; border: 1px solid #abefc6 !important; }
.msg-red { background: #fef3f2 !important; color: #b42318 !important; border: 1px solid #fecdca !important; }
.quick-menu { border-color: var(--border) !important; box-shadow: 0 12px 28px rgba(16,24,40,.14) !important; }
.quick-menu a:hover { background: #eff4ff !important; color: #1849a9 !important; }
.bar-fill { background: #175cd3 !important; }.bar-fill.warning { background: #f79009 !important; }
.metric-accent, .kpi-accent { color: #175cd3 !important; }
/* Default theme is light. Dark remains optional and uses neutral enterprise colors. */
html[data-theme="dark"] { --bg:#0f1728; --surface:#162033; --text:#f2f4f7; --muted:#98a2b3; --border:#2b3850; }
html[data-theme="dark"] body, html[data-theme="dark"] .workspace { background:#0f1728 !important; color:#f2f4f7; }
html[data-theme="dark"] #nav, html[data-theme="dark"] .topbar, html[data-theme="dark"] .card,
html[data-theme="dark"] .panel, html[data-theme="dark"] .table-wrap, html[data-theme="dark"] .stat-card,
html[data-theme="dark"] .kpi-card, html[data-theme="dark"] .page-card { background:#162033 !important; border-color:#2b3850 !important; }
html[data-theme="dark"] .brand-title, html[data-theme="dark"] h1, html[data-theme="dark"] h2,
html[data-theme="dark"] h3, html[data-theme="dark"] .page-header h1 { color:#f2f4f7 !important; }
html[data-theme="dark"] #nav a, html[data-theme="dark"] #nav summary, html[data-theme="dark"] tbody td { color:#d0d5dd !important; }
html[data-theme="dark"] #nav a:hover, html[data-theme="dark"] #nav summary:hover, html[data-theme="dark"] tbody tr:hover td { background:#1d2a41 !important; }
html[data-theme="dark"] input, html[data-theme="dark"] select, html[data-theme="dark"] textarea,
html[data-theme="dark"] .button.secondary, html[data-theme="dark"] .btn-icon, html[data-theme="dark"] .theme-toggle { background:#1d2a41 !important; color:#f2f4f7 !important; border-color:#34435d !important; }
html[data-theme="dark"] thead th { background:#1d2a41 !important; color:#b7c1d1 !important; }
@media (max-width: 800px) {
  .workspace { margin-left: 0 !important; }
  #nav { width: min(88vw, 310px); box-shadow: 12px 0 36px rgba(16,24,40,.22) !important; }
  main { padding: 18px 14px 36px; }
}

/* =====================================================================
   Classic Maintenance Workspace Theme
   Adapted across ApexFleet from the supplied desktop maintenance UI.
   ===================================================================== */
:root {
  --classic-blue:#2f5d8f; --classic-blue-dark:#233a5a; --classic-blue-active:#345f8f;
  --classic-action:#4d8ed9; --classic-canvas:#f5f5f5; --classic-line:#d8d8d8;
  --classic-text:#474747; --classic-muted:#929292; --classic-green:#69bd68;
  --classic-orange:#ff8514; --classic-red:#e75b62;
  --sidebar-width:188px; --topbar-height:80px; --radius:1px; --control-radius:2px;
}
html,body{background:#f5f5f5!important;color:var(--classic-text);font-family:"Segoe UI",Tahoma,Arial,sans-serif;font-size:14px}
#nav{width:188px!important;background:var(--classic-blue-dark)!important;border-right:0!important;color:#fff!important;padding:0!important;box-shadow:none!important}
.brand{height:80px;padding:18px 14px!important;background:#eef0f2!important;border-bottom:1px solid #d2d2d2!important;gap:9px!important}
.brand-mark{width:30px!important;height:30px!important;border-radius:2px!important;background:#315f92!important;box-shadow:none!important}
.brand-title{color:#334f6f!important;font-size:17px!important;font-weight:600!important}.brand-subtitle{color:#7f8a96!important;font-size:9px!important}
.org-switcher,.org-badge{margin:0!important;padding:10px 12px!important;border-radius:0!important;background:#203650!important;border:0!important;color:#cdd8e6!important}
.org-switcher label{color:#9fb0c4!important}.org-select{border:1px solid #59728f!important;background:#2b4667!important;color:#fff!important;border-radius:0!important}
#nav>div:nth-of-type(3){margin:0!important;gap:0!important}
#nav a,#nav summary{min-height:54px;padding:0 15px!important;border-radius:0!important;color:#e3e8ee!important;font-weight:400!important;display:flex;align-items:center;gap:10px;border-left:3px solid transparent}
#nav a:hover,#nav summary:hover{background:#2b4b70!important;color:#fff!important}
#nav a.active,#nav .has-active>summary{background:var(--classic-blue-active)!important;color:#fff!important;box-shadow:none!important;border-left-color:#8eb8e9!important}
#nav .flyout{left:188px!important;background:#fff!important;border:1px solid #cfcfcf!important;box-shadow:3px 5px 12px rgba(0,0,0,.14)!important}
#nav .flyout a{color:#4b4b4b!important;min-height:40px!important;border-left:0!important}#nav .flyout a:hover{background:#eaf2fb!important;color:#265c93!important}
.nav-footer{background:#203650!important;border-top:1px solid #415873!important;padding:9px 10px!important}.user-pill strong{color:#fff!important}.user-pill small{color:#aebdcd!important}.avatar{background:#4b77a5!important;color:#fff!important}.btn-signout{background:transparent!important;color:#d6e0ea!important;border:1px solid #56708d!important;border-radius:2px!important}
.workspace{margin-left:188px!important;background:#f5f5f5!important}.classic-toolbar{height:80px!important;padding:0 12px!important;background:linear-gradient(#fafafa,#efefef)!important;border-bottom:1px solid #d6d6d6!important;box-shadow:none!important;display:flex;align-items:center;justify-content:space-between;gap:14px;position:sticky;top:0;z-index:90}
.toolbar-primary{display:flex;align-items:center;gap:3px;min-width:0;flex:1}.toolbar-account{display:flex;align-items:center;gap:7px;white-space:nowrap;color:#666;font-size:12px}.toolbar-divider{color:#b8b8b8}.toolbar-command{height:54px;padding:0 10px;color:#4e4e4e!important;background:transparent!important;border:0!important;border-radius:0!important;display:inline-flex;align-items:center;gap:5px;text-decoration:none;cursor:pointer;font-weight:400!important;box-shadow:none!important}.toolbar-command:hover{background:#e5e5e5!important;color:#1f578e!important}.command-icon{width:25px;height:25px;border-radius:50%;background:#4c91d0;color:#fff;font-size:25px;line-height:23px;text-align:center;font-weight:300}.command-glyph{font-size:24px;color:#8c8c8c;line-height:1}.toolbar-menu{position:relative}.toolbar-menu summary{list-style:none}.toolbar-menu summary::-webkit-details-marker{display:none}.toolbar-menu .quick-menu{top:61px;left:0;min-width:210px;border-radius:0!important;border:1px solid #cfcfcf!important;box-shadow:3px 5px 12px rgba(0,0,0,.15)!important}.toolbar-search{margin-left:14px;max-width:360px;flex:1}.toolbar-search input{width:100%;height:36px!important;min-height:36px!important;border-radius:3px!important;background:#fff!important;border:1px solid #cfcfcf!important;box-shadow:inset 0 1px 2px rgba(0,0,0,.03)!important}.toolbar-icon-button,.toolbar-help{width:29px;height:29px;border:1px solid #bfc7cf;background:#fff;color:#3774aa;border-radius:50%;display:inline-grid;place-items:center;text-decoration:none;cursor:pointer}.toolbar-user{color:#666}.toolbar-org{color:#777}.mobile-menu{display:none!important}
main{max-width:none!important;margin:0!important;padding:26px 20px 36px!important;background:#f7f7f7}.heading{margin-bottom:26px!important}.heading h1,.page-header h1,h1{font-size:22px!important;font-weight:400!important;color:#4d4d4d!important;letter-spacing:0!important}.heading small{font-size:12px;color:#969696!important}
.card,.panel,.table-wrap,.stat-card,.kpi-card,.page-card,.pro-kpi-card,.dashboard-panel{background:#fff!important;border:1px solid var(--classic-line)!important;border-radius:0!important;box-shadow:none!important}.card:hover,.stat-card:hover,.kpi-card:hover,.pro-kpi-card:hover{transform:none!important;box-shadow:none!important}
.pro-kpi-card{border-top:4px solid #6388ff!important;padding:14px!important}.pro-kpi-card.accent-orange{border-top-color:#ff9a39!important}.pro-kpi-card.accent-red{border-top-color:#e75b62!important}.pro-kpi-title{font-size:15px!important;color:#777!important;font-weight:400!important}.pro-kpi-num{font-size:31px!important;font-weight:300!important;color:#666!important}.pro-kpi-split{border-top:1px solid #ededed!important;color:#999!important}.txt-red{color:#ed3434!important}.txt-amber{color:#e49300!important}
.button,.btn,.btn-primary,.btn-quick-action,button[type="submit"]{min-height:32px!important;border-radius:2px!important;font-weight:400!important;background:var(--classic-action)!important;border:1px solid #3f82ce!important;color:#fff!important;box-shadow:none!important;padding:6px 14px!important}.button:hover,.btn:hover,.btn-primary:hover,button[type="submit"]:hover{background:#397cc8!important;transform:none!important}.button.secondary{background:#fff!important;color:#555!important;border:1px solid #cfcfcf!important}.button.secondary:hover{background:#f0f0f0!important}
input,select,textarea{border-radius:2px!important;border:1px solid #cfcfcf!important;background:#fff!important;color:#4d4d4d!important;box-shadow:none!important;min-height:34px!important}input:focus,select:focus,textarea:focus{border-color:#5d9bd6!important;box-shadow:0 0 0 1px #5d9bd6!important}label{color:#666!important;font-weight:400!important}
.tablewrap,.table-wrap{overflow:auto;border:1px solid #d7d7d7!important}table{font-size:13px!important}thead th{position:sticky;top:0;background:#fff!important;color:#555!important;font-size:12px!important;text-transform:none!important;letter-spacing:0!important;font-weight:400!important;border-bottom:1px solid #ddd!important;padding:11px 10px!important}tbody td{height:48px;padding:8px 10px!important;color:#666!important;border-bottom:1px solid #e5e5e5!important}tbody tr:hover td{background:#e9f3ff!important}tbody tr:nth-child(even) td{background:#fcfcfc}tbody tr:nth-child(even):hover td{background:#e9f3ff!important}.row-link{color:#2e79bd!important}.action-icon{border-radius:2px!important;background:#4d8ed9!important;color:#fff!important;border:1px solid #4382c9!important}.action-icon:hover{background:#397cc8!important;color:#fff!important}
.tag{border-radius:1px!important;padding:3px 7px!important;font-weight:400!important}.tag-green,.badge-success,.status-completed,.status-available,.status-verified{background:#eaf6ea!important;color:#478c47!important;border-color:#bcdcbc!important}.tag-red,.badge-danger,.status-unsafe,.status-critical,.status-cancelled{background:#fff0f0!important;color:#c43c43!important;border-color:#efb9b9!important}.tag-orange,.badge-warning,.status-pendingapproval,.status-overdue{background:#fff5e8!important;color:#c6730d!important;border-color:#f2cca0!important}.tag-blue,.badge-info,.status-open,.status-inprogress,.status-confirmed,.status-dispatched{background:#eaf3fd!important;color:#2f71ad!important;border-color:#b8d1ea!important}
.filter-bar,.form-card{padding:14px!important}.filter-bar{background:#fff!important}.form-grid{gap:16px!important}.form-actions{border-top:1px solid #ddd!important;padding-top:14px!important}.message{border-radius:0!important;box-shadow:none!important}
.quick-menu a{min-height:35px!important;color:#555!important;padding:8px 12px!important}.quick-menu a:hover{background:#eaf2fb!important;color:#285f98!important}.quick-menu-title{background:#f3f3f3;border-bottom:1px solid #ddd!important;color:#777!important}
.bar-chart{border-color:#ddd!important}.bar-fill{background:#f5b65a!important;border:1px solid #dd9c3e}.donut{filter:none}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}
html[data-theme="dark"] body{background:#f5f5f5!important;color:#474747!important}html[data-theme="dark"] #nav{background:var(--classic-blue-dark)!important}html[data-theme="dark"] .workspace,html[data-theme="dark"] main{background:#f5f5f5!important}html[data-theme="dark"] .classic-toolbar,html[data-theme="dark"] .card,html[data-theme="dark"] .panel,html[data-theme="dark"] .table-wrap,html[data-theme="dark"] .stat-card,html[data-theme="dark"] .kpi-card,html[data-theme="dark"] .page-card{background:#fff!important;color:#474747!important;border-color:#d8d8d8!important}
@media(max-width:1050px){.toolbar-search{max-width:240px}.toolbar-account .toolbar-user,.toolbar-account .toolbar-divider{display:none}}
@media(max-width:800px){#nav{width:min(84vw,290px)!important}.workspace{margin-left:0!important}.classic-toolbar{height:58px!important;padding:0 9px!important}.mobile-menu{display:inline-flex!important}.toolbar-command{height:44px;padding:0 7px!important}.toolbar-command:not(.command-primary),.toolbar-search,.toolbar-account .toolbar-org{display:none!important}.toolbar-menu .quick-menu{top:51px}.brand{height:64px}main{padding:18px 12px 30px!important}.pro-kpi-grid{grid-template-columns:1fr 1fr!important}}
@media(max-width:520px){.pro-kpi-grid{grid-template-columns:1fr!important}.toolbar-primary{flex:0}.toolbar-account{margin-left:auto}}

/* =====================================================================
   ApexFleet Operations Suite Theme
   Inspired by the attached enterprise planning workspace screenshots.
   ===================================================================== */
:root{--suite-navy:#193b64;--suite-navy-dark:#102f54;--suite-blue:#197fbd;--suite-side:#fff;--suite-line:#d7dee7;--suite-soft:#f1f5f8;--suite-text:#26374b;--suite-width:250px;--suite-top:44px;--sidebar-width:250px;--topbar-height:44px}
html,body{background:#fff!important;color:var(--suite-text);font-family:"Segoe UI",Arial,sans-serif;font-size:14px}
#nav{width:var(--suite-width)!important;background:#fff!important;border-right:4px solid #d4dae2!important;color:#26374b!important;padding:0!important;box-shadow:none!important}
.brand{height:44px!important;padding:5px 14px!important;background:var(--suite-navy)!important;border:0!important;gap:8px!important}.brand-mark{width:28px!important;height:28px!important;background:#fff!important;border-radius:2px!important}.brand-mark svg{stroke:var(--suite-navy)!important}.brand-title{color:#fff!important;font-size:20px!important;font-weight:700!important}.brand-subtitle{display:none}
.sidebar-search{height:31px;margin:1px 2px 2px;padding:0 6px;display:flex;align-items:center;gap:5px;border:1px solid #aeb8c4;background:#fff}.sidebar-search span{color:#617188}.sidebar-search input{height:27px!important;min-height:27px!important;border:0!important;padding:2px!important;box-shadow:none!important;font-size:12px}
.org-switcher,.org-badge{margin:0!important;border-radius:0!important;border:0!important;border-top:1px solid #e4e8ed!important;border-bottom:1px solid #e4e8ed!important;background:#f8fafc!important;color:#3c4b5f!important;padding:7px 10px!important}.org-switcher label{color:#6b788a!important}.org-select{background:#fff!important;color:#26374b!important;border:1px solid #bdc7d2!important;height:29px!important;min-height:29px!important}
#nav>div:nth-of-type(3){margin:0!important;gap:0!important}#nav a,#nav summary{min-height:29px!important;padding:0 9px!important;border-radius:0!important;border-left:0!important;border-bottom:1px solid #e3e7ec!important;color:#2c3d52!important;background:#fff!important;font-size:12.5px;font-weight:400!important}#nav a:hover,#nav summary:hover{background:#edf4fb!important;color:#174f80!important}#nav a.active,#nav .has-active>summary{background:#e4eef8!important;color:#123f69!important;box-shadow:inset 4px 0 0 #1b6fa8!important}.nav-group>summary:before{content:"›";font-size:17px;color:#7f8c9d;margin-right:5px}.nav-group[open]>summary:before{content:"⌄"}.nav-group .flyout{position:static!important;display:none;box-shadow:none!important;border:0!important;border-bottom:1px solid #e0e5eb!important;background:#f8fafc!important;margin:0!important}.nav-group[open] .flyout{display:block}.nav-group .flyout a{padding-left:31px!important;min-height:29px!important;background:#f8fafc!important;border-bottom:1px solid #e8ecf0!important}.nav-footer{background:#f7f9fb!important;border-top:1px solid #d9dfe6!important;padding:7px!important}.user-pill strong{color:#26374b!important}.user-pill small{color:#748195!important}.avatar{background:#dfeaf5!important;color:#174f80!important}.btn-signout{background:#fff!important;color:#41536a!important;border:1px solid #b7c3d0!important}
.workspace{margin-left:var(--suite-width)!important;background:#fff!important}.suite-toolbar{height:44px!important;min-height:44px;padding:0 10px!important;background:var(--suite-navy)!important;border:0!important;color:#fff!important;display:grid!important;grid-template-columns:1fr auto 1fr;align-items:center;position:sticky;top:0;z-index:90;box-shadow:none!important}.suite-toolbar-left,.suite-toolbar-right{display:flex;align-items:center;gap:10px}.suite-toolbar-right{justify-content:flex-end}.suite-title{font-size:23px;font-weight:700;color:#fff!important;text-decoration:none}.suite-title span{font-size:15px;font-weight:400}.suite-command{color:#e9f0f7!important;text-decoration:none;background:transparent!important;border:0!important;padding:0 1px!important;height:44px;display:inline-flex;align-items:center;gap:5px;font-weight:400!important;cursor:pointer;box-shadow:none!important}.suite-command:hover{color:#fff!important;background:rgba(255,255,255,.08)!important}.suite-command span{font-size:18px}.suite-disabled{opacity:.6;cursor:default}.suite-menu{position:relative}.suite-menu summary{list-style:none}.suite-menu summary::-webkit-details-marker{display:none}.suite-menu .quick-menu{top:43px;left:0;border-radius:0!important;border:1px solid #aeb9c5!important;box-shadow:2px 5px 12px rgba(0,0,0,.18)!important}.suite-org,.suite-user{color:#fff}.suite-chevron{font-size:18px}.suite-icon-button,.suite-help{width:24px;height:24px;padding:0;border:0;background:transparent;color:#fff;border-radius:50%;display:inline-grid;place-items:center;text-decoration:none}.suite-help{border:1px solid rgba(255,255,255,.65);font-weight:700}.mobile-menu{display:inline-grid!important}
main{max-width:none!important;margin:0!important;padding:16px 16px 28px!important;background:#fff!important}.heading{margin-bottom:14px!important}.heading h1,.page-header h1,h1{font-size:22px!important;color:#074c78!important;font-weight:500!important}.heading small{color:#6b7888!important}
.card,.panel,.table-wrap,.stat-card,.kpi-card,.page-card,.pro-kpi-card,.dashboard-panel{border:1px solid #cbd5df!important;border-radius:7px!important;background:#fff!important;box-shadow:none!important}.pro-kpi-card{border-top:1px solid #cbd5df!important}.pro-kpi-title{color:#343b44!important}.pro-kpi-num{color:#3e3e3e!important} .dashboard-grid>.card,.dashboard-panel{background:#f3f6f8!important}
.button,.btn,.btn-primary,.btn-quick-action,button[type="submit"]{background:#197fbd!important;border-color:#197fbd!important;border-radius:5px!important}.button.secondary{background:#fff!important;color:#344960!important;border-color:#b9c5d1!important}
input,select,textarea{border:1px solid #bcc7d3!important;border-radius:5px!important;background:#fff!important;color:#26374b!important}.filter-bar{background:#f5f7f9!important}.tablewrap,.table-wrap{border-radius:6px!important}thead th{background:#f5f7f9!important;color:#31445a!important}tbody tr:hover td{background:#dfecfa!important}.row-link{color:#006bd6!important}.quick-menu a:hover{background:#e9f2fb!important;color:#005da8!important}
/* Login follows the attached centered white panel on a deep navy canvas. */
.suite-login-shell{min-height:100vh!important;margin:0!important;display:grid!important;place-items:center!important;background:#062d58!important;padding:30px!important}.suite-login-card{width:min(480px,calc(100vw - 32px));background:#fff;border-radius:15px;padding:30px 66px 16px;box-shadow:0 8px 24px rgba(0,0,0,.14);text-align:center}.suite-login-brand{display:flex;justify-content:center;align-items:center;gap:10px;color:#24205c;font-size:38px;margin-bottom:12px}.suite-login-brand strong{color:#177fbd}.suite-login-mark{width:52px;height:52px;border-radius:3px;background:linear-gradient(180deg,#1385c8 0 48%,#24205c 48%);color:#fff;display:grid;place-items:center;font-size:29px;font-weight:700}.suite-login-card h1{font-size:25px!important;color:#111!important;font-weight:400!important;margin:0 0 28px}.suite-login-form{display:grid;gap:14px}.suite-login-form input,.suite-login-form select{height:36px!important;min-height:36px!important}.suite-login-button{width:180px;margin:0 auto 25px;height:40px;background:#177fbd!important}.suite-login-help{font-size:12px;color:#66778a;margin:0}.alert-error{text-align:left}
@media(max-width:900px){.suite-title{font-size:18px}.suite-command.suite-disabled,.suite-toolbar-left>a{display:none!important}.suite-toolbar{grid-template-columns:auto 1fr auto}.suite-title{text-align:center}.suite-org{display:none}.workspace{margin-left:0!important}#nav{width:min(86vw,300px)!important}.suite-login-card{padding:28px 30px 18px}}
@media(max-width:520px){.suite-title{font-size:16px}.suite-toolbar-left{gap:4px}.suite-login-brand{font-size:30px}.suite-login-card h1{font-size:21px!important}.suite-login-card{padding:25px 20px 16px}}

/* =====================================================================
   Operations Suite visibility correction
   The suite is intentionally single-theme to avoid inherited dark-theme
   rules making headings and dashboard content white on a white canvas.
   ===================================================================== */
html,html[data-theme="dark"]{color-scheme:light!important;background:#fff!important}
html[data-theme="dark"] body,html[data-theme="dark"] .workspace,html[data-theme="dark"] main{background:#fff!important;color:#26374b!important}
html[data-theme="dark"] #nav{background:#fff!important;color:#26374b!important;border-right-color:#d4dae2!important}
html[data-theme="dark"] .brand{background:#193b64!important}
html[data-theme="dark"] .brand-title{color:#fff!important}
html[data-theme="dark"] .sidebar-search,html[data-theme="dark"] .org-switcher,html[data-theme="dark"] .org-badge,html[data-theme="dark"] #nav a,html[data-theme="dark"] #nav summary{background:#fff!important;color:#2c3d52!important;border-color:#e3e7ec!important}
html[data-theme="dark"] #nav a:hover,html[data-theme="dark"] #nav summary:hover{background:#edf4fb!important;color:#174f80!important}
html[data-theme="dark"] #nav a.active,html[data-theme="dark"] #nav .has-active>summary{background:#e4eef8!important;color:#123f69!important}
html[data-theme="dark"] .suite-toolbar{background:#193b64!important;color:#fff!important}
html[data-theme="dark"] .suite-title,html[data-theme="dark"] .suite-command,html[data-theme="dark"] .suite-org,html[data-theme="dark"] .suite-user,html[data-theme="dark"] .suite-icon-button,html[data-theme="dark"] .suite-help{color:#fff!important}
html[data-theme="dark"] h1,html[data-theme="dark"] h2,html[data-theme="dark"] h3,html[data-theme="dark"] h4,html[data-theme="dark"] .heading h1,html[data-theme="dark"] .page-header h1{color:#074c78!important}
html[data-theme="dark"] p,html[data-theme="dark"] .muted,html[data-theme="dark"] small{color:#66778a!important}
html[data-theme="dark"] .card,html[data-theme="dark"] .panel,html[data-theme="dark"] .table-wrap,html[data-theme="dark"] .stat-card,html[data-theme="dark"] .kpi-card,html[data-theme="dark"] .page-card,html[data-theme="dark"] .pro-kpi-card,html[data-theme="dark"] .dashboard-panel{background:#fff!important;color:#26374b!important;border-color:#cbd5df!important}
html[data-theme="dark"] input,html[data-theme="dark"] select,html[data-theme="dark"] textarea,html[data-theme="dark"] .button.secondary{background:#fff!important;color:#26374b!important;border-color:#bcc7d3!important}
html[data-theme="dark"] thead th{background:#f5f7f9!important;color:#31445a!important}
html[data-theme="dark"] tbody td{background:#fff!important;color:#344960!important;border-color:#e5eaf0!important}
html[data-theme="dark"] tbody tr:hover td{background:#dfecfa!important}
html[data-theme="dark"] .pro-kpi-title,html[data-theme="dark"] .pro-kpi-num{color:#343b44!important}
@media(min-width:901px){#nav{display:flex!important;visibility:visible!important;opacity:1!important;transform:none!important;left:0!important}.workspace{margin-left:250px!important;width:calc(100% - 250px)!important}}
html.high-contrast{filter:contrast(1.08)}
html.high-contrast .suite-toolbar{background:#0d2f55!important}
html.high-contrast #nav a.active,html.high-contrast #nav .has-active>summary{box-shadow:inset 5px 0 0 #005a9c!important}

/* =====================================================================
   Compact workspace pass
   Removes unused visual space while preserving readable touch targets.
   ===================================================================== */
:root{--suite-width:220px;--sidebar-width:220px;--suite-top:42px;--topbar-height:42px}
#nav{width:220px!important;min-height:100vh!important;display:flex!important;flex-direction:column!important}
.brand{height:42px!important;padding:4px 10px!important}.brand-mark{width:27px!important;height:27px!important}.brand-title{font-size:18px!important}
.sidebar-search{margin:4px 6px!important;height:30px!important}.org-switcher,.org-badge{padding:5px 7px!important}
#nav>div:nth-of-type(3){flex:0 1 auto!important;overflow-y:auto!important;min-height:0!important}
#nav a,#nav summary{min-height:27px!important;padding:0 7px!important;font-size:12px!important}
.nav-group .flyout a{padding-left:27px!important;min-height:27px!important}
.nav-footer{margin-top:auto!important;padding:6px!important;gap:6px!important;background:#f7f9fb!important}.user-pill{padding:2px 4px!important}.avatar{width:30px!important;height:30px!important}.btn-signout{min-height:32px!important;padding:4px 8px!important}
.workspace{margin-left:220px!important;width:calc(100% - 220px)!important;min-height:100vh!important}
.suite-toolbar{height:42px!important;min-height:42px!important;padding:0 8px!important}.suite-command{height:42px!important}.suite-title{font-size:21px!important}
main{padding:12px 12px 22px!important}.heading{margin-bottom:10px!important}.heading h1,.page-header h1,h1{margin-top:4px!important;margin-bottom:3px!important}.heading small{display:block;line-height:1.3}
.pro-kpi-grid{gap:10px!important;margin-bottom:10px!important}.pro-kpi-card{padding:11px 14px!important;min-height:0!important}.pro-kpi-num{margin:7px 0!important}.pro-kpi-split{padding-top:7px!important}
.pro-main-grid,.dashboard-grid{gap:10px!important}.dashboard-panel,.card,.panel{padding:14px!important}.tablewrap,.table-wrap{margin-top:8px!important}
thead th{padding:9px 9px!important}tbody td{height:43px!important;padding:7px 9px!important}
@media(min-width:901px){#nav{width:220px!important}.workspace{margin-left:220px!important;width:calc(100% - 220px)!important}}
@media(max-width:900px){.workspace{margin-left:0!important;width:100%!important}#nav{width:min(86vw,280px)!important}}

/* Tighten the spacing between the left chevron and module icon. */
#nav details.nav-group > summary {
  display: grid !important;
  grid-template-columns: 12px 18px minmax(0, 1fr) 10px !important;
  align-items: center !important;
  column-gap: 2px !important;
  padding: 0 6px !important;
}
#nav details.nav-group > summary::before {
  width: 12px !important;
  margin: 0 !important;
  justify-self: start !important;
  line-height: 1 !important;
}
#nav details.nav-group > summary > svg,
#nav details.nav-group > summary > .nav-icon {
  width: 16px !important;
  height: 16px !important;
  margin: 0 !important;
  justify-self: center !important;
}
#nav details.nav-group > summary::after {
  margin: 0 !important;
  justify-self: end !important;
}
#nav details.nav-group > summary > span:not(.nav-icon) {
  min-width: 0 !important;
  margin: 0 !important;
}

/* Real-time global search */
.sidebar-search.live-search{position:relative;overflow:visible!important;padding-right:28px!important;z-index:130}
.sidebar-search.live-search input{width:100%}.search-clear{position:absolute;right:4px;top:3px;width:23px;height:23px;border:0;background:transparent;color:#68778a;font-size:18px;line-height:1;cursor:pointer;padding:0}
.live-search-results{position:absolute;top:33px;left:0;width:300px;max-height:420px;overflow:auto;background:#fff;border:1px solid #aeb9c5;box-shadow:3px 8px 18px rgba(16,42,70,.19);z-index:500}.live-search-result{display:block!important;min-height:auto!important;padding:8px 10px!important;border:0!important;border-bottom:1px solid #e7ebef!important;background:#fff!important;text-decoration:none}.live-search-result:hover,.live-search-result.active{background:#e6f1fc!important;box-shadow:inset 3px 0 0 #1b6fa8!important}.search-result-label{display:block;color:#145f9b;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.search-result-meta{display:block;color:#6b7888;font-size:11px;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.live-search-loading,.live-search-empty{padding:12px;color:#67768a;background:#fff;font-size:12px}.live-search-empty{color:#8a5260}
@media(max-width:800px){.live-search-results{width:calc(100vw - 24px);max-width:340px}}

@media (min-width: 901px) {
  #nav { overflow: visible !important; z-index: 120 !important; }
  #nav details.nav-group { position: relative !important; }
  #nav details.nav-group[open] > .flyout,
  #nav details.nav-group:hover > .flyout {
    display: block !important; position: absolute !important; left: 100% !important; right: auto !important; top: 0 !important; min-width: 230px !important; z-index: 300 !important;
  }
}
.org-dropdown-right { position: relative; display: inline-block; }
.org-dropdown-right > summary { list-style: none; cursor: pointer; display: inline-flex; align-items: center; gap: 5px; padding: 4px 8px; border-radius: 6px; }
.org-dropdown-right > summary::-webkit-details-marker { display: none; }
.org-dropdown-right > summary:hover { background: rgba(255,255,255,0.12); }
.org-dropdown-menu { position: absolute; right: 0; left: auto; top: calc(100% + 6px); min-width: 220px; background: #fff; color: #1e293b; border: 1px solid #cbd5e1; border-radius: 8px; box-shadow: 0 12px 28px rgba(15,23,42,0.22); padding: 6px; z-index: 400; }
.org-dropdown-header { font-size: 11px; font-weight: 700; text-transform: uppercase; letter-spacing: 0.05em; color: #64748b; padding: 6px 10px; }
.org-dropdown-divider { height: 1px; background: #e2e8f0; margin: 4px 0; }
.org-dropdown-item { width: 100%; background: transparent; border: 0; text-align: left; padding: 8px 10px; border-radius: 6px; font-size: 13px; color: #1e293b; cursor: pointer; display: flex; align-items: center; justify-content: space-between; }
.org-dropdown-item:hover { background: #eff6ff; color: #1d4ed8; }
.org-dropdown-item.active { background: #dbeafe; color: #1e40af; font-weight: 700; }

/* Account controls moved from sidebar footer to the top-right toolbar. */
.top-user-menu{position:relative;color:#fff}.top-user-menu>summary{list-style:none}.top-user-menu>summary::-webkit-details-marker{display:none}
.top-user-trigger{display:flex;align-items:center;gap:8px;min-height:38px;padding:3px 8px;border-radius:4px;cursor:pointer;user-select:none}
.top-user-trigger:hover,.top-user-menu[open] .top-user-trigger{background:rgba(255,255,255,.13)}
.top-user-avatar{display:inline-grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#e9f4ff;color:#174f7f;font-weight:700;flex:0 0 auto}
.top-user-avatar.large{width:36px;height:36px}.top-user-text{display:flex;flex-direction:column;line-height:1.15;max-width:170px}.top-user-text strong{font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.top-user-text small{font-size:11px;color:rgba(255,255,255,.78)}
.top-user-dropdown{position:absolute;right:0;top:calc(100% + 6px);z-index:1200;width:245px;padding:8px;background:#fff;color:#1d2a38;border:1px solid #b9c4cf;border-radius:4px;box-shadow:0 8px 24px rgba(0,0,0,.22)}
.top-user-dropdown-head{display:flex;align-items:center;gap:10px;padding:8px;border-bottom:1px solid #e4e9ee;margin-bottom:6px}.top-user-dropdown-head span:last-child{display:flex;flex-direction:column}.top-user-dropdown-head small{color:#687684;margin-top:2px}
.top-user-dropdown>a,.top-user-signout{display:flex;width:100%;min-height:36px;align-items:center;padding:7px 9px;border:0;border-radius:3px;background:transparent;color:#1d2a38;text-decoration:none;font:inherit;text-align:left;cursor:pointer;box-sizing:border-box}.top-user-dropdown>a:hover,.top-user-signout:hover{background:#eef4f9}.top-user-signout{color:#a01f2d}
html[data-theme="dark"] .top-user-dropdown{background:#172536;color:#fff;border-color:#496077}html[data-theme="dark"] .top-user-dropdown-head{border-color:#354b60}html[data-theme="dark"] .top-user-dropdown-head small{color:#b6c5d4}html[data-theme="dark"] .top-user-dropdown>a,html[data-theme="dark"] .top-user-signout{color:#fff}html[data-theme="dark"] .top-user-dropdown>a:hover,html[data-theme="dark"] .top-user-signout:hover{background:#263b50}
@media(max-width:700px){.top-user-text{display:none}.top-user-trigger{padding:3px}.top-user-dropdown{right:-36px;width:min(245px,calc(100vw - 20px))}}

/* Sidebar search containment and global navigation administration. */
.sidebar-search{position:relative!important;display:flex!important;width:calc(100% - 12px)!important;max-width:calc(100% - 12px)!important;margin:6px!important;padding:0 34px 0 8px!important;box-sizing:border-box!important;overflow:visible!important}
.sidebar-search>span[aria-hidden="true"]{flex:0 0 auto!important}.sidebar-search input[type="search"]{display:block!important;flex:1 1 auto!important;width:0!important;min-width:0!important;max-width:100%!important;padding:2px 0!important;box-sizing:border-box!important;text-overflow:ellipsis!important;white-space:nowrap!important;overflow:hidden!important}
.sidebar-search .search-clear{position:absolute!important;right:7px!important;top:50%!important;transform:translateY(-50%)!important;width:24px!important;height:24px!important;min-width:24px!important;padding:0!important;margin:0!important;border:0!important;background:transparent!important;display:grid!important;place-items:center!important;z-index:2!important}
.sidebar-search .search-clear[hidden]{display:none!important}.sidebar-search input[type="search"]::-webkit-search-cancel-button{display:none!important}



/* Text action buttons: action controls use words, not icons. */
.btn-symbol,.action-icon{width:auto!important;min-width:0!important;height:36px!important;padding:0 14px!important;font-size:13px!important;line-height:1!important}
.action-group .button,.heading-actions .button{white-space:nowrap!important}


/* Navigation maximize/minimize and uppercase text actions v4 */
#navPaneToggle{display:inline-flex!important;align-items:center!important;justify-content:center!important;width:30px!important;min-width:30px!important;height:30px!important;padding:0!important;font-size:18px!important;font-weight:800!important;line-height:1!important;cursor:pointer!important}
body.nav-pane-collapsed #nav,.nav-pane-collapsed .sidebar,.nav-pane-collapsed .nav-rail{display:none!important}
body.nav-pane-collapsed .app-shell,body.nav-pane-collapsed .workspace,body.nav-pane-collapsed main{margin-left:0!important;padding-left:0!important}
.text-action-control,.button,.btn,button[type="submit"],button[type="button"],input[type="submit"]{text-transform:uppercase!important;letter-spacing:.035em!important}
main .button svg,main button svg,.content .button svg,.content button svg,.heading-actions svg,.action-group svg{display:none!important}
@media (max-width:760px){#navPaneToggle{display:inline-flex!important}}


/* ApexFleet system-wide button standard v1 */
:root {
  --af-btn-primary:#1976d2;
  --af-btn-primary-hover:#125ea9;
  --af-btn-text:#172033;
  --af-btn-border:#94a3b8;
  --af-btn-danger:#b42318;
  --af-btn-disabled:#e2e8f0;
}

/* All visible actions use words, uppercase labels and predictable dimensions. */
.button,
a.button,
.btn,
button,
input[type="submit"],
input[type="button"],
.submit-row input {
  box-sizing:border-box!important;
  display:inline-flex!important;
  align-items:center!important;
  justify-content:center!important;
  width:auto!important;
  min-width:86px!important;
  min-height:38px!important;
  height:auto!important;
  padding:9px 16px!important;
  border:1px solid var(--af-btn-primary)!important;
  border-radius:7px!important;
  background:var(--af-btn-primary)!important;
  color:#fff!important;
  font:700 13px/1.2 "Segoe UI",Arial,sans-serif!important;
  letter-spacing:.04em!important;
  text-align:center!important;
  text-decoration:none!important;
  text-transform:uppercase!important;
  white-space:nowrap!important;
  overflow:visible!important;
  opacity:1!important;
  cursor:pointer!important;
  box-shadow:none!important;
}
.button:hover,a.button:hover,.btn:hover,button:hover,input[type="submit"]:hover,input[type="button"]:hover {
  background:var(--af-btn-primary-hover)!important;
  border-color:var(--af-btn-primary-hover)!important;
  color:#fff!important;
}
.button.secondary,a.button.secondary,.btn.secondary,button.secondary {
  background:#fff!important;
  border-color:var(--af-btn-border)!important;
  color:var(--af-btn-text)!important;
}
.button.secondary:hover,a.button.secondary:hover,.btn.secondary:hover,button.secondary:hover {
  background:#e8eef5!important;
  border-color:#475569!important;
  color:#0f172a!important;
}
.button.danger,a.button.danger,.btn-danger,button.danger,
button[aria-label*="Delete"],a[aria-label*="Delete"] {
  background:var(--af-btn-danger)!important;
  border-color:var(--af-btn-danger)!important;
  color:#fff!important;
}
.button:focus-visible,a.button:focus-visible,.btn:focus-visible,button:focus-visible,input[type="submit"]:focus-visible,input[type="button"]:focus-visible {
  outline:3px solid rgba(25,118,210,.30)!important;
  outline-offset:2px!important;
}
button:disabled,.button[aria-disabled="true"],input:disabled[type="submit"] {
  background:var(--af-btn-disabled)!important;
  border-color:#cbd5e1!important;
  color:#64748b!important;
  cursor:not-allowed!important;
  opacity:1!important;
}
.heading-actions,.action-group,.form-actions,.filter-actions,.status-controls {
  display:flex!important;
  align-items:center!important;
  flex-wrap:wrap!important;
  gap:10px!important;
}
/* Compact table actions remain readable, but never become icon squares. */
td .button,td a.button,td button,.tag button {
  min-width:68px!important;
  min-height:32px!important;
  padding:6px 11px!important;
  font-size:12px!important;
}
/* Hide action SVGs only. Dashboard informational SVGs remain visible. */
.heading-actions svg,.action-group .button svg,.form-actions svg,td .button svg,button[data-action] svg {display:none!important}
.btn-symbol,.action-icon {
  width:auto!important;
  min-width:86px!important;
  height:auto!important;
  min-height:38px!important;
  padding:9px 16px!important;
}
/* Navigation pane arrows are the only symbolic action exception. */
#navPaneToggle {
  width:30px!important;
  min-width:30px!important;
  height:30px!important;
  min-height:30px!important;
  padding:0!important;
  border-color:rgba(255,255,255,.35)!important;
  background:rgba(255,255,255,.10)!important;
  color:#fff!important;
  font-size:18px!important;
  letter-spacing:0!important;
}
/* Search clear remains a compact word action. */
#navSearchClear,.search-clear {
  min-width:46px!important;
  min-height:24px!important;
  padding:2px 6px!important;
  background:transparent!important;
  border:0!important;
  color:#334155!important;
  font-size:10px!important;
}
@media(max-width:520px){
  .heading-actions,.action-group,.form-actions{width:100%!important}
  .heading-actions>* ,.form-actions>*{flex:1 1 auto!important}
}


/* ApexFleet dashboard action alignment v1 */
.dashboard-action-column{width:112px!important;min-width:112px!important;text-align:center!important;white-space:nowrap!important}
.dashboard-action-cell{width:112px!important;min-width:112px!important;text-align:center!important;vertical-align:middle!important;white-space:nowrap!important;padding-left:8px!important;padding-right:8px!important}
.dashboard-issue-wo,.dashboard-queue-action,.dashboard-report-action{
  display:inline-flex!important;align-items:center!important;justify-content:center!important;
  min-width:94px!important;height:36px!important;min-height:36px!important;padding:0 12px!important;
  border-radius:6px!important;font-size:12px!important;font-weight:700!important;line-height:1!important;
  text-transform:uppercase!important;white-space:nowrap!important;word-break:normal!important;overflow-wrap:normal!important;
}
.dashboard-queue-action,.dashboard-report-action{min-width:124px!important}
.pro-dash-cols table{table-layout:fixed!important;width:100%!important}
.pro-dash-cols table th:first-child,.pro-dash-cols table td:first-child{width:23%!important}
.pro-dash-cols table th:nth-child(2),.pro-dash-cols table td:nth-child(2){width:auto!important}
.pro-dash-cols .card>div:first-child{gap:12px!important;flex-wrap:wrap!important}
@media(max-width:760px){.dashboard-action-column,.dashboard-action-cell{width:102px!important;min-width:102px!important}.dashboard-issue-wo{min-width:88px!important;padding:0 9px!important}}


/* ApexFleet professional A4 print report v1 */
@page { size: A4 portrait; margin: 12mm 14mm 14mm; }
@media print {
  html,body{background:#fff!important;color:#172033!important;font-family:Arial,"Segoe UI",sans-serif!important;font-size:9.5pt!important;line-height:1.35!important}
  body{-webkit-print-color-adjust:exact!important;print-color-adjust:exact!important;margin:0!important;padding:0!important}
  /* Remove application chrome and browser-oriented controls from formal reports. */
  header,.topbar,.app-header,#nav,.sidebar,.nav-rail,.org-switcher,.user-menu,.heading-actions,.no-print,button,.button,[data-action="print"]{display:none!important}
  .app-shell,.workspace,.content,main,.main-content,.page-content{display:block!important;width:100%!important;max-width:none!important;margin:0!important;padding:0!important;background:#fff!important;box-shadow:none!important;border:0!important}
  .print-report{display:block!important;width:100%!important;max-width:182mm!important;margin:0 auto!important;padding:0!important;background:#fff!important;color:#172033!important}
  .print-report .card,.print-report .panel,.print-report .detail-card{border:0!important;box-shadow:none!important;border-radius:0!important;background:#fff!important;padding:0!important;margin:0!important}
  /* Compact, professional report header. */
  .print-report h1{font-size:20pt!important;line-height:1.05!important;color:#123b63!important;margin:0 0 2mm!important;letter-spacing:-.02em!important}
  .print-report h2,.print-report h3,.print-section-title{font-size:10pt!important;line-height:1.2!important;text-transform:uppercase!important;letter-spacing:.07em!important;color:#123b63!important;margin:5mm 0 2mm!important;padding:2.5mm 3mm!important;background:#eef4fa!important;border-left:2.5mm solid #1976d2!important;break-after:avoid-page!important}
  .print-report .subtitle,.print-report .muted{color:#5f6f82!important;font-size:8.5pt!important}
  /* Two-column record summary, with no oversized blank areas. */
  .print-report .detail-grid,.print-report .record-grid,.print-report dl{display:grid!important;grid-template-columns:1fr 1fr!important;gap:0 5mm!important;margin:0!important}
  .print-report .detail-item,.print-report .field-row,.print-report dl>div{min-height:13mm!important;padding:2.2mm 0!important;border-bottom:.2mm solid #dbe3ec!important;break-inside:avoid!important}
  .print-report dt,.print-report .field-label,.print-report .label{display:block!important;margin:0 0 1mm!important;color:#68778a!important;font-size:7.5pt!important;font-weight:700!important;letter-spacing:.06em!important;text-transform:uppercase!important}
  .print-report dd,.print-report .field-value,.print-report .value{display:block!important;margin:0!important;color:#172033!important;font-size:9.5pt!important;font-weight:600!important;overflow-wrap:anywhere!important}
  /* Tables must remain compact and repeat their headers. */
  .print-report table{width:100%!important;border-collapse:collapse!important;table-layout:fixed!important;margin:2mm 0 0!important;font-size:8.3pt!important;break-inside:auto!important}
  .print-report thead{display:table-header-group!important}
  .print-report tr{break-inside:avoid!important;break-after:auto!important}
  .print-report th{padding:2.2mm!important;background:#123b63!important;color:#fff!important;border:.2mm solid #123b63!important;font-size:7.5pt!important;text-transform:uppercase!important;letter-spacing:.04em!important;text-align:left!important}
  .print-report td{padding:2.2mm!important;border:.2mm solid #dbe3ec!important;vertical-align:top!important;overflow-wrap:anywhere!important}
  .print-report tbody tr:nth-child(even) td{background:#f7f9fc!important}
  /* Keep the approval section together and avoid a nearly empty second page. */
  .print-signatures,.signature-grid{display:grid!important;grid-template-columns:repeat(3,1fr)!important;gap:5mm!important;margin-top:7mm!important;padding-top:4mm!important;border-top:.5mm solid #123b63!important;break-inside:avoid!important;page-break-inside:avoid!important}
  .print-signatures>*,.signature-grid>*{min-height:24mm!important;padding:2mm 0!important;border-top:.4mm solid #172033!important;background:#fff!important}
  .print-signatures strong,.signature-grid strong{font-size:8.5pt!important;color:#172033!important}
  /* Prevent stale site footer/URL blocks from consuming another sheet. */
  footer,.site-footer,.app-footer{display:none!important}
  a{color:#172033!important;text-decoration:none!important}
  a[href]::after{content:none!important}
  .print-report *{max-width:100%!important}
}


/* ApexFleet Compact Enterprise Suite UI v2 */
:root {
  --af-navy: #123254;
  --af-navy-border: #0b223b;
  --af-blue: #1976d2;
  --af-blue-hover: #125ea9;
  --af-line: #d4dce6;
  --af-soft: #f4f6f9;
  --af-text: #1e293b;
  --af-muted: #64748b;
}

html, body {
  background: #ffffff !important;
  color: var(--af-text) !important;
  font-size: 13px !important;
  line-height: 1.35 !important;
}

/* --- 42px Unified Deep-Navy Topbar --- */
header.topbar {
  height: 42px !important;
  min-height: 42px !important;
  padding: 0 10px !important;
  background: var(--af-navy) !important;
  border-bottom: 1px solid var(--af-navy-border) !important;
  box-shadow: none !important;
}
header.topbar .topbar-left,
header.topbar .topbar-right {
  gap: 8px !important;
}
header.topbar .brand {
  font-size: 16px !important;
  padding: 2px 4px !important;
  gap: 7px !important;
}
header.topbar .brand img {
  width: 20px !important;
  height: 20px !important;
}
header.topbar .topbar-title {
  font-size: 14px !important;
  font-weight: 700 !important;
  letter-spacing: 0.01em !important;
}
header.topbar .org-dropdown > summary {
  padding: 3px 9px !important;
  font-size: 12px !important;
  border-radius: 4px !important;
  min-height: 28px !important;
}
header.topbar .user-summary {
  padding: 1px 6px !important;
  gap: 6px !important;
}
header.topbar .user-avatar {
  width: 24px !important;
  height: 24px !important;
  font-size: 11px !important;
}

/* --- 215px Compact Inline Accordion Sidebar --- */
.app-layout {
  min-height: calc(100vh - 42px) !important;
}
aside#nav {
  width: 215px !important;
  min-width: 215px !important;
  max-width: 215px !important;
  min-height: calc(100vh - 42px) !important;
  padding: 6px 0 !important;
  background: #ffffff !important;
  border-right: 3px solid #dbe2ea !important;
  gap: 0 !important;
}
aside#nav .nav-search-wrap {
  padding: 0 6px 6px !important;
  margin-bottom: 2px !important;
  border-bottom: 1px solid #e2e8f0 !important;
}
aside#nav #moduleNavSearch {
  height: 30px !important;
  min-height: 30px !important;
  padding: 3px 24px 3px 8px !important;
  border-radius: 3px !important;
  font-size: 12px !important;
  background: #ffffff !important;
  border: 1px solid #cbd5e1 !important;
}
aside#nav #navSearchClear {
  right: 8px !important;
  top: 3px !important;
  height: 24px !important;
  min-height: 24px !important;
}
aside#nav > a.nav-link,
aside#nav details.nav-group > summary {
  min-height: 29px !important;
  padding: 4px 8px !important;
  margin: 0 !important;
  border-radius: 0 !important;
  border-bottom: 1px solid #eef2f6 !important;
  font-size: 12.5px !important;
  gap: 7px !important;
}
aside#nav > a.nav-link.nav-selected,
aside#nav > a.nav-link.active,
aside#nav details.nav-group.has-active > summary {
  background: #e6f0fa !important;
  color: #0f3b66 !important;
  font-weight: 600 !important;
  box-shadow: inset 3px 0 0 var(--af-blue) !important;
}
aside#nav details.nav-group[open] > .flyout,
aside#nav details.nav-group:hover > .flyout {
  position: static !important;
  left: auto !important;
  top: auto !important;
  width: 100% !important;
  min-width: 0 !important;
  max-height: none !important;
  padding: 0 !important;
  margin: 0 !important;
  border: 0 !important;
  border-radius: 0 !important;
  box-shadow: none !important;
  background: #f8fafc !important;
}
aside#nav details.nav-group:not([open]) > .flyout {
  display: none !important;
}
aside#nav .flyout a {
  min-height: 27px !important;
  padding: 4px 10px 4px 28px !important;
  border-radius: 0 !important;
  border-bottom: 1px solid #edf2f7 !important;
  font-size: 12px !important;
}
aside#nav .flyout a.active {
  background: #dbeafe !important;
  color: #0f3b66 !important;
  font-weight: 600 !important;
}

body.nav-pane-collapsed aside#nav,
body.sidebar-collapsed aside#nav {
  display: none !important;
}

/* --- High-Density Main Content & 3-Column Forms --- */
main.main-content {
  padding: 10px 14px 24px !important;
  background: #ffffff !important;
}
.heading {
  margin-bottom: 8px !important;
  padding-bottom: 6px !important;
  border-bottom: 1px solid var(--af-line) !important;
}
.heading h1, h1 {
  font-size: 17px !important;
  font-weight: 700 !important;
  color: #0f3b66 !important;
  margin: 0 !important;
}
.card, .form-card, .tablewrap, .pro-kpi-card {
  border: 1px solid var(--af-line) !important;
  border-radius: 4px !important;
  padding: 10px 12px !important;
  box-shadow: none !important;
  margin-bottom: 10px !important;
}
.pro-kpi-grid {
  gap: 8px !important;
  margin-bottom: 10px !important;
}
.pro-kpi-num {
  font-size: 24px !important;
  margin: 3px 0 4px !important;
}
.pro-dash-cols {
  gap: 10px !important;
}

.form-grid {
  display: grid !important;
  grid-template-columns: repeat(3, minmax(0, 1fr)) !important;
  gap: 8px 12px !important;
}
.form-group label {
  font-size: 11.5px !important;
  font-weight: 600 !important;
  margin-bottom: 2px !important;
  color: #334155 !important;
}
input, select, textarea, .form-control {
  min-height: 30px !important;
  height: 30px !important;
  padding: 3px 8px !important;
  font-size: 12.5px !important;
  border-radius: 3px !important;
  border: 1px solid #cbd5e1 !important;
}
textarea {
  height: auto !important;
  min-height: 58px !important;
}
.form-actions {
  margin-top: 10px !important;
  padding-top: 8px !important;
  gap: 6px !important;
}

thead th {
  padding: 6px 8px !important;
  font-size: 11px !important;
  background: #f1f5f9 !important;
}
tbody td {
  height: 32px !important;
  padding: 4px 8px !important;
  font-size: 12.5px !important;
}
.button, a.button, button[type="submit"], button[type="button"] {
  min-height: 30px !important;
  height: 30px !important;
  min-width: 74px !important;
  padding: 0 11px !important;
  font-size: 11.5px !important;
  border-radius: 3px !important;
}
td .button, td a.button, td button {
  min-height: 24px !important;
  height: 24px !important;
  min-width: 56px !important;
  padding: 0 8px !important;
  font-size: 11px !important;
}
#navPaneToggle {
  width: 28px !important;
  min-width: 28px !important;
  height: 28px !important;
  min-height: 28px !important;
}

/* --- Login Screen Polish --- */
.suite-login-card {
  width: min(430px, calc(100vw - 24px)) !important;
  padding: 24px 36px 20px !important;
  border-radius: 10px !important;
}
.suite-login-brand {
  font-size: 30px !important;
  margin-bottom: 6px !important;
}
.suite-login-mark {
  width: 40px !important;
  height: 40px !important;
  font-size: 22px !important;
}
.suite-login-card h1 {
  font-size: 20px !important;
  margin-bottom: 16px !important;
}
.suite-login-form {
  gap: 10px !important;
}
.suite-login-form input,
.suite-login-form select {
  height: 36px !important;
  min-height: 36px !important;
  padding: 5px 10px !important;
  line-height: 1.4 !important;
  font-size: 13px !important;
}
.suite-login-button {
  height: 36px !important;
  min-height: 36px !important;
  margin: 4px auto 12px !important;
}

@media (max-width: 1024px) {
  .form-grid {
    grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
  }
}
@media (max-width: 680px) {
  .form-grid {
    grid-template-columns: 1fr !important;
  }
}

```

### `static/js/app.js`
```js
const menu = document.getElementById('menu');
const nav = document.getElementById('nav');
const navGroups = document.querySelectorAll('aside details.nav-group');


// Highlight active link and parent category based on current URL path
const currentPath = window.location.pathname;
document.querySelectorAll('aside a[href]').forEach((link) => {
  const href = link.getAttribute('href');
  if (href === currentPath || (href !== '/' && currentPath.startsWith(href))) {
    link.classList.add('active');
    const parentGroup = link.closest('details.nav-group');
    if (parentGroup) parentGroup.classList.add('has-active');
  }
});

// Single open flyout + desktop hover + click toggle
navGroups.forEach((group) => {
  group.addEventListener('toggle', () => {
    if (group.open) {
      navGroups.forEach((other) => {
        if (other !== group) other.removeAttribute('open');
      });
    }
  });

  // Hover auto-open disabled to keep strictly one module open at a time

  group.addEventListener('mouseleave', () => {
    if (window.innerWidth > 800) {
      group.removeAttribute('open');
    }
  });
});

document.addEventListener('click', (e) => {
  if (nav && !nav.contains(e.target)) {
    navGroups.forEach((group) => group.removeAttribute('open'));
  }
});

// Elegant UI: accessible mobile navigation and local light/dark preference.
const navScrim = document.getElementById('nav-scrim');
const themeToggle = document.getElementById('theme-toggle');
function setNav(open) {
  if (!nav || !menu) return;
  nav.classList.toggle('open', open);
  menu.setAttribute('aria-expanded', String(open));
  if (navScrim) {
    navScrim.classList.toggle('show', open);
    navScrim.setAttribute('aria-hidden', String(!open));
  }
}
if (menu && nav) {
  menu.addEventListener('click', () => setNav(!nav.classList.contains('open')));
}
if (navScrim) navScrim.addEventListener('click', () => setNav(false));
document.addEventListener('keydown', (event) => {
  if (event.key === 'Escape') setNav(false);
});
// Operations Suite uses one controlled light theme for predictable contrast.
try { localStorage.removeItem('apexfleet-theme'); } catch (e) {}
delete document.documentElement.dataset.theme;
if (themeToggle) {
  themeToggle.textContent = '☼';
  themeToggle.setAttribute('aria-label', 'ApexFleet display settings');
  themeToggle.setAttribute('title', 'ApexFleet display settings');
  themeToggle.addEventListener('click', () => {
    document.documentElement.classList.toggle('high-contrast');
  });
}


// Permission-aware, tenant-scoped live search.
(() => {
  const form = document.querySelector('.live-search');
  if (!form) return;
  const input = form.querySelector('input[type="search"]');
  const panel = form.querySelector('.live-search-results');
  const clear = form.querySelector('.search-clear');
  const endpoint = form.dataset.searchUrl;
  let timer = null;
  let controller = null;
  let activeIndex = -1;

  const escapeHtml = (value) => String(value).replace(/[&<>'"]/g, (ch) => ({
    '&': '&amp;', '<': '&lt;', '>': '&gt;', "'": '&#39;', '"': '&quot;'
  }[ch]));

  const close = () => {
    panel.hidden = true;
    panel.innerHTML = '';
    activeIndex = -1;
    input.setAttribute('aria-expanded', 'false');
  };

  const setActive = (index) => {
    const items = [...panel.querySelectorAll('[role="option"]')];
    if (!items.length) return;
    activeIndex = (index + items.length) % items.length;
    items.forEach((item, i) => item.classList.toggle('active', i === activeIndex));
    items[activeIndex].scrollIntoView({ block: 'nearest' });
  };

  const render = (data) => {
    const rows = data.results || [];
    if (!rows.length) {
      panel.innerHTML = '<div class="live-search-empty">No matching records</div>';
    } else {
      panel.innerHTML = rows.map((row) => `
        <a role="option" href="${escapeHtml(row.url)}" class="live-search-result">
          <span class="search-result-label">${escapeHtml(row.label)}</span>
          <span class="search-result-meta">${escapeHtml(row.subtitle)}</span>
        </a>`).join('');
    }
    panel.hidden = false;
    input.setAttribute('aria-expanded', 'true');
    activeIndex = -1;
  };

  const search = async () => {
    const query = input.value.trim();
    clear.hidden = !query;
    if (query.length < 2) {
      close();
      return;
    }
    if (controller) controller.abort();
    controller = new AbortController();
    panel.hidden = false;
    panel.innerHTML = '<div class="live-search-loading">Searching…</div>';
    input.setAttribute('aria-expanded', 'true');
    try {
      const response = await fetch(`${endpoint}?q=${encodeURIComponent(query)}`, {
        headers: { 'X-Requested-With': 'XMLHttpRequest' },
        credentials: 'same-origin',
        signal: controller.signal
      });
      if (!response.ok) throw new Error('Search request failed');
      render(await response.json());
    } catch (error) {
      if (error.name !== 'AbortError') {
        panel.innerHTML = '<div class="live-search-empty">Search unavailable</div>';
      }
    }
  };

  input.addEventListener('input', () => {
    window.clearTimeout(timer);
    timer = window.setTimeout(search, 220);
  });
  input.addEventListener('keydown', (event) => {
    if (panel.hidden) return;
    if (event.key === 'ArrowDown') { event.preventDefault(); setActive(activeIndex + 1); }
    else if (event.key === 'ArrowUp') { event.preventDefault(); setActive(activeIndex - 1); }
    else if (event.key === 'Enter' && activeIndex >= 0) {
      event.preventDefault();
      panel.querySelectorAll('[role="option"]')[activeIndex].click();
    } else if (event.key === 'Escape') { close(); input.blur(); }
  });
  clear.addEventListener('click', () => {
    input.value = '';
    clear.hidden = true;
    close();
    input.focus();
  });
  document.addEventListener('click', (event) => {
    if (!form.contains(event.target)) close();
  });
  form.addEventListener('submit', (event) => {
    const first = panel.querySelector('[role="option"]');
    if (!panel.hidden && first) {
      event.preventDefault();
      window.location.assign(first.href);
    }
  });
})();

// Prevent duplicate record creation while preserving HTML5 validation.
(() => {
  document.querySelectorAll('form').forEach((form) => {
    form.addEventListener('submit', () => {
      const selector = form.id ? `button[type="submit"][form="${CSS.escape(form.id)}"], #${CSS.escape(form.id)} button[type="submit"]` : null;
      const buttons = selector ? document.querySelectorAll(selector) : form.querySelectorAll('button[type="submit"]');
      buttons.forEach((button) => {
        button.disabled = true;
        button.setAttribute('aria-disabled', 'true');
        button.dataset.originalText = button.textContent;
        button.textContent = 'Saving…';
      });
    });
  });
})();


/* ApexFleet CSP-safe search and filter wiring v2 */
document.addEventListener('DOMContentLoaded', () => {
  const byId = (id) => document.getElementById(id);

  // Current sidebar global search markup from templates/base.html.
  const input = byId('moduleNavSearch');
  const resultBox = byId('globalLiveResults');
  const clearButton = byId('navSearchClear');
  let searchTimer;
  let searchAbort;
  const escapeHtml2 = (value) => String(value ?? '').replace(/[&<>'"]/g, (ch) => ({'&':'&amp;','<':'&lt;','>':'&gt;',"'":'&#39;','"':'&quot;'}[ch]));
  function closeResults() {
    if (resultBox) { resultBox.style.display='none'; resultBox.innerHTML=''; }
  }
  async function currentGlobalSearch() {
    if (!input) return;
    const raw=input.value.trim();
    const q=raw.toLowerCase();
    if (clearButton) clearButton.style.display=raw ? 'flex' : 'none';
    document.querySelectorAll('#nav details.nav-group').forEach((group) => {
      const title=(group.querySelector('summary')?.textContent || '').toLowerCase();
      let matches=0;
      group.querySelectorAll('.flyout a').forEach((link) => {
        const hit=!q || title.includes(q) || link.textContent.toLowerCase().includes(q);
        link.style.display=hit ? 'flex' : 'none';
        if (hit) matches++;
      });
      group.style.display=matches ? '' : 'none';
    });
    if (!resultBox || raw.length < 2) { closeResults(); return; }
    if (searchAbort) searchAbort.abort();
    searchAbort=new AbortController();
    resultBox.style.display='block';
    resultBox.innerHTML='<div style="padding:10px 12px">Searching...</div>';
    try {
      const endpoint=input.dataset.searchUrl || '/api/live-search/';
      const response=await fetch(endpoint+'?q='+encodeURIComponent(raw),{credentials:'same-origin',headers:{'X-Requested-With':'XMLHttpRequest'},signal:searchAbort.signal});
      if (!response.ok) throw new Error('HTTP '+response.status);
      const data=await response.json();
      const items=data.results || [];
      resultBox.innerHTML=items.length ? items.map((item) => '<a href="'+escapeHtml2(item.url)+'"><span class="res-title">'+escapeHtml2(item.label)+'</span><span class="res-meta">'+escapeHtml2(item.subtitle)+'</span></a>').join('') : '<div style="padding:10px 12px">No matching records found.</div>';
    } catch (error) {
      if (error.name !== 'AbortError') resultBox.innerHTML='<div style="padding:10px 12px;color:#b91c1c">Search unavailable</div>';
    }
  }
  if (input) input.addEventListener('input', () => { clearTimeout(searchTimer); searchTimer=setTimeout(currentGlobalSearch,220); });
  if (clearButton && input) clearButton.addEventListener('click', () => { input.value=''; currentGlobalSearch(); input.focus(); });

  // Core module table search, status filter and sort.
  const body=byId('realtimeTableBody');
  if (body) {
    const search=byId('realtimeTableSearch'), status=byId('realtimeStatusFilter'), sort=byId('realtimeSortSelect');
    const reset=byId('realtimeResetBtn'), count=byId('liveRowCount'), noMatch=byId('noFilterMatchRow');
    const form=byId('realtimeFilterForm');
    if (form) form.addEventListener('submit',(e)=>e.preventDefault());
    const apply=()=>{
      const q=(search?.value||'').trim().toLowerCase(), st=(status?.value||'').toLowerCase(), order=sort?.value||'-created_at';
      const rows=[...body.querySelectorAll('tr[data-label]')];
      rows.sort((a,b)=> order==='created_at' ? +(a.dataset.created||0)- +(b.dataset.created||0) : order==='-updated_at' ? +(b.dataset.updated||0)- +(a.dataset.updated||0) : order==='alpha_asc' ? (a.dataset.label||'').localeCompare(b.dataset.label||'') : order==='alpha_desc' ? (b.dataset.label||'').localeCompare(a.dataset.label||'') : +(b.dataset.created||0)- +(a.dataset.created||0));
      let shown=0;
      rows.forEach((row)=>{ body.appendChild(row); const hit=(!q || row.textContent.toLowerCase().includes(q)) && (!st || (row.dataset.status||'').toLowerCase()===st); row.style.display=hit?'':'none'; if(hit) shown++; });
      if(noMatch){body.appendChild(noMatch);noMatch.style.display=rows.length&&shown===0?'':'none';}
      if(count) count.textContent=shown+' record(s) found';
      if(reset) reset.style.display=(q||st||order!=='-created_at')?'inline-flex':'none';
    };
    search?.addEventListener('input',apply); status?.addEventListener('change',apply); sort?.addEventListener('change',apply);
    reset?.addEventListener('click',()=>{if(search)search.value='';if(status)status.value='';if(sort)sort.value='-created_at';apply();});
  }

  // Release 3 and Release 4 list search/sort.
  const relBody=byId('relLiveBody');
  if (relBody) {
    const search=byId('relLiveSearch'), sort=byId('relLiveSort'), count=byId('relLiveCount');
    const apply=()=>{const q=(search?.value||'').trim().toLowerCase(), order=sort?.value||'-created';const rows=[...relBody.querySelectorAll('tr[data-label]')];rows.sort((a,b)=>order==='created'?+(a.dataset.created||0)- +(b.dataset.created||0):order==='alpha_asc'?(a.dataset.label||'').localeCompare(b.dataset.label||''):order==='alpha_desc'?(b.dataset.label||'').localeCompare(a.dataset.label||''):+(b.dataset.created||0)- +(a.dataset.created||0));let shown=0;rows.forEach((row)=>{relBody.appendChild(row);const hit=!q||row.textContent.toLowerCase().includes(q);row.style.display=hit?'':'none';if(hit)shown++;});if(count)count.textContent=shown+' record(s) found';};
    search?.addEventListener('input',apply); sort?.addEventListener('change',apply);
  }
});


/* ApexFleet similar-page CSP handlers v3 */
document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('[data-action="print"]').forEach((b)=>b.addEventListener('click',()=>window.print()));
  document.querySelectorAll('[data-action="submit-on-change"]').forEach((el)=>el.addEventListener('change',()=>el.form?.requestSubmit()));

  const add=document.getElementById('addCustomCheckRowBtn');
  const body=document.getElementById('checklistBody');
  if(add && body) add.addEventListener('click',()=>{
    const tr=document.createElement('tr'); tr.style.background='#fffbeb';
    tr.innerHTML='<td>'+(body.rows.length+1)+'</td><td><input type="text" name="custom_label[]" placeholder="Enter custom inspection check item..." required></td><td><select name="custom_severity[]"><option value="Minor">Minor</option><option value="Major" selected>Major</option><option value="Critical">Critical</option></select></td><td><select name="custom_result[]"><option value="Pass" selected>Pass</option><option value="Fail">Fail</option><option value="NA">N/A</option></select></td><td style="display:flex;gap:6px"><input type="text" name="custom_comment[]" placeholder="Comment if Fail..."><button type="button" class="button secondary" data-remove-custom-row="1">&times;</button></td>';
    body.appendChild(tr);
  });
  document.addEventListener('click',(e)=>{const b=e.target.closest('[data-remove-custom-row]');if(b)b.closest('tr')?.remove();});

  const adminSearch=document.getElementById('adminIndexSearch');
  if(adminSearch){
    document.querySelectorAll('#content-main .module').forEach((mod)=>{
      const caption=mod.querySelector('caption, h2'), table=mod.querySelector('table');
      if(!caption||!table||mod.querySelector('details.admin-module-dropdown'))return;
      const details=document.createElement('details');details.className='admin-module-dropdown';
      const summary=document.createElement('summary');summary.textContent=caption.textContent.trim();caption.remove();
      details.append(summary,table);mod.appendChild(details);
    });
    adminSearch.addEventListener('input',()=>{const q=adminSearch.value.trim().toLowerCase();document.querySelectorAll('#content-main .module').forEach((mod)=>{let visible=0;mod.querySelectorAll('tbody tr').forEach((row)=>{const hit=!q||row.textContent.toLowerCase().includes(q);row.style.display=hit?'':'none';if(hit)visible++;});mod.style.display=visible?'':'none';const d=mod.querySelector('details');if(d)d.open=Boolean(q&&visible);});});
  }
});


/* ApexFleet navigation pane toggle and text-action enforcement v4 */
document.addEventListener('DOMContentLoaded', () => {
  const root=document.documentElement;
  const toggle=document.getElementById('navPaneToggle');
  const nav=document.getElementById('nav') || document.querySelector('.sidebar, .nav-rail, aside');
  const storageKey='apexfleet.navigation.collapsed';
  const setState=(collapsed, persist=true)=>{
    root.classList.toggle('nav-pane-collapsed',collapsed);
    document.body.classList.toggle('nav-pane-collapsed',collapsed);
    if(nav){nav.classList.toggle('is-collapsed',collapsed);nav.setAttribute('aria-hidden',collapsed?'true':'false');}
    if(toggle){
      toggle.textContent=collapsed?'»':'«';
      toggle.setAttribute('aria-expanded',collapsed?'false':'true');
      toggle.setAttribute('aria-label',collapsed?'Maximize navigation':'Minimize navigation');
      toggle.title=collapsed?'Maximize navigation':'Minimize navigation';
    }
    if(persist){try{localStorage.setItem(storageKey,collapsed?'1':'0');}catch(_){}}
  };
  let collapsed=false;
  try{collapsed=localStorage.getItem(storageKey)==='1';}catch(_){}
  setState(collapsed,false);
  toggle?.addEventListener('click',(event)=>{event.preventDefault();setState(!document.body.classList.contains('nav-pane-collapsed'));});

  // Make visible page actions descriptive and uppercase. Navigation arrows are the only icon exception.
  const actionSelector='main a.button, main button, .content a.button, .content button, .heading-actions a, .heading-actions button, .action-group a, .action-group button';
  document.querySelectorAll(actionSelector).forEach((el)=>{
    if(el.id==='navPaneToggle')return;
    const visible=(el.textContent||'').replace(/\s+/g,' ').trim();
    const accessible=el.getAttribute('aria-label')||el.getAttribute('title')||'';
    if(!visible && accessible)el.textContent=accessible;
    el.classList.add('text-action-control');
  });
});


/* ApexFleet reliable organization switching v1 */
document.addEventListener('submit',(event)=>{
  const form=event.target;
  if(!(form instanceof HTMLFormElement))return;
  const submitter=event.submitter;
  if(submitter && submitter.name && submitter.value){
    let preserved=form.querySelector('input[data-preserved-submitter="true"]');
    if(!preserved){
      preserved=document.createElement('input');
      preserved.type='hidden';
      preserved.dataset.preservedSubmitter='true';
      form.appendChild(preserved);
    }
    preserved.name=submitter.name;
    preserved.value=submitter.value;
  }
  if(form.matches('[data-no-submit-lock="true"]')){
    form.querySelectorAll('button[type="submit"]').forEach((button)=>{
      button.disabled=false;
      button.removeAttribute('aria-disabled');
    });
  }
},true);

```

### `templates/base.html`
```html
{% load static %}
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block title %}ApexFleet{% endblock %}</title>
    <link rel="icon" href="{% static 'img/apexfleet-icon.svg' %}">
    <link rel="stylesheet" href="{% static 'css/app.css' %}?v=20261119_202135">

    <style>
        * { box-sizing: border-box; }

        html, body {
            margin: 0 !important;
            padding: 0 !important;
            font-family: "Segoe UI", Inter, Arial, sans-serif !important;
            background: #f1f5f9 !important;
            color: #1e293b !important;
        }

        /* --- Deep Navy Topbar --- */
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
        }

        /* --- Top-Right Dropdowns --- */
        header.topbar .org-dropdown { position: relative !important; }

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
            z-index: 200 !important;
            overflow: visible !important;
        }

        /* Global Search Box in Sidebar */
        aside#nav .nav-search-wrap {
            position: relative !important;
            padding: 0 10px 10px !important;
            border-bottom: 1px solid #eef2f6 !important;
            margin-bottom: 6px !important;
        }

        aside#nav #moduleNavSearch {
            width: 100% !important;
            height: 36px !important;
            min-height: 36px !important;
            padding: 6px 28px 6px 10px !important;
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

        aside#nav #navSearchClear {
            position: absolute !important;
            right: 16px !important;
            top: 6px !important;
            width: 22px !important;
            height: 22px !important;
            min-height: 22px !important;
            padding: 0 !important;
            border: 0 !important;
            background: transparent !important;
            color: #64748b !important;
            font-size: 16px !important;
            cursor: pointer !important;
            display: none;
            align-items: center !important;
            justify-content: center !important;
        }

        aside#nav #globalLiveResults {
            position: absolute !important;
            left: 10px !important;
            top: 42px !important;
            width: 310px !important;
            max-height: 400px !important;
            overflow-y: auto !important;
            background: #ffffff !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 9px !important;
            box-shadow: 0 14px 32px rgba(15, 23, 42, 0.22) !important;
            z-index: 1500 !important;
            display: none;
        }

        aside#nav #globalLiveResults a {
            display: block !important;
            padding: 9px 12px !important;
            border-bottom: 1px solid #f1f5f9 !important;
            text-decoration: none !important;
            color: #1e293b !important;
            background: #ffffff !important;
        }

        aside#nav #globalLiveResults a:hover {
            background: #eff6ff !important;
        }

        aside#nav #globalLiveResults .res-title {
            display: block !important;
            font-size: 13px !important;
            font-weight: 600 !important;
            color: #123254 !important;
        }

        aside#nav #globalLiveResults .res-meta {
            display: block !important;
            font-size: 11px !important;
            color: #64748b !important;
            margin-top: 2px !important;
        }

        /* Sidebar Top-Level Items: ONLY ONE SELECTED AT A TIME */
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
            color: #123254 !important;
        }

        aside#nav > a.nav-link:hover,
        aside#nav details.nav-group > summary:hover {
            background: #f1f5f9 !important;
            color: #123254 !important;
        }

        /* Highlight ONLY the single .nav-selected item (Dashboard OR the one open/active module) */
        aside#nav > a.nav-link.nav-selected,
        aside#nav details.nav-group.nav-selected > summary,
        aside#nav details.nav-group[open] > summary {
            background: #e0edff !important;
            color: #123254 !important;
            font-weight: 600 !important;
            box-shadow: inset 3px 0 0 #1976d2 !important;
        }

        /* Icons ONLY on Dashboard and top-level modules */
        aside#nav .nav-mod-icon {
            width: 18px !important;
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            flex-shrink: 0 !important;
            color: #1976d2 !important;
            font-size: 14px !important;
        }

        /* Right-Hand Flyout Dropdown: ONLY opens when [open] is set by JS click */
        aside#nav details.nav-group:not([open]) > .flyout {
            display: none !important;
        }

        aside#nav details.nav-group[open] > .flyout {
            display: flex !important;
            flex-direction: column !important;
            gap: 2px !important;
            position: absolute !important;
            left: calc(100% - 4px) !important;
            top: 0 !important;
            min-width: 225px !important;
            max-height: calc(100vh - 70px) !important;
            overflow-y: auto !important;
            padding: 8px !important;
            margin: 0 !important;
            background: #ffffff !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 9px !important;
            box-shadow: 0 12px 30px rgba(15, 23, 42, 0.18) !important;
            z-index: 1100 !important;
        }

        /* Submenu links inside flyout: NO ICONS, clean single-line text */
        aside#nav .flyout a {
            display: flex !important;
            align-items: center !important;
            justify-content: flex-start !important;
            min-height: 35px !important;
            padding: 7px 12px !important;
            margin: 0 !important;
            border: 0 !important;
            border-radius: 6px !important;
            background: transparent !important;
            color: #334155 !important;
            font-size: 13px !important;
            font-weight: 400 !important;
            text-decoration: none !important;
            white-space: nowrap !important;
            box-shadow: none !important;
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

        /* --- Standardized Action Buttons --- */
        .button, a.button, button[type="submit"], .btn-standard {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            gap: 6px !important;
            height: 36px !important;
            min-height: 36px !important;
            padding: 0 14px !important;
            border-radius: 7px !important;
            font-size: 13px !important;
            font-weight: 600 !important;
            text-decoration: none !important;
            cursor: pointer !important;
            border: 1px solid #1976d2 !important;
            background: #1976d2 !important;
            color: #ffffff !important;
            box-shadow: none !important;
            white-space: nowrap !important;
        }

        .button:hover, a.button:hover, button[type="submit"]:hover {
            background: #1565c0 !important;
            border-color: #1565c0 !important;
            color: #ffffff !important;
        }

        .button.secondary, a.button.secondary {
            background: #ffffff !important;
            color: #334155 !important;
            border: 1px solid #cbd5e1 !important;
        }

        .button.secondary:hover, a.button.secondary:hover {
            background: #f8fafc !important;
            color: #0f172a !important;
            border-color: #94a3b8 !important;
        }

        .button.danger, a.button.danger {
            background: #dc2626 !important;
            border-color: #dc2626 !important;
            color: #ffffff !important;
        }

        .btn-symbol {
            width: 36px !important;
            min-width: 36px !important;
            height: 36px !important;
            padding: 0 !important;
        }

        /* --- Main Content --- */
        main.main-content {
            flex: 1 !important;
            min-width: 0 !important;
            width: auto !important;
            margin: 0 !important;
            padding: 12px 20px !important;
            background: #f1f5f9 !important;
        }

        .messages { margin-bottom: 15px !important; }
        .message {
            padding: 11px 15px !important;
            margin-bottom: 8px !important;
            border-radius: 7px !important;
            background: #e0f2fe !important;
            color: #075985 !important;
            border: 1px solid #bae6fd !important;
        }

        body.sidebar-collapsed aside#nav { display: none !important; }

        @media (max-width: 768px) {
            header.topbar { padding: 0 10px !important; }
            header.topbar .topbar-title { display: none !important; }
            aside#nav { width: 220px !important; min-width: 220px !important; }
            aside#nav details.nav-group[open] > .flyout {
                position: static !important;
                box-shadow: none !important;
                border: 0 !important;
                padding-left: 22px !important;
            }
            main.main-content { padding: 14px !important; }
        }
    
        /* --- Top-Left Header Action Buttons (New, Save, Delete) --- */
        header.topbar .header-crud-actions {
            display: inline-flex !important;
            align-items: center !important;
            gap: 6px !important;
            margin-left: 6px !important;
        }

        header.topbar .hdr-btn {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            gap: 5px !important;
            height: 30px !important;
            min-height: 30px !important;
            padding: 0 11px !important;
            border-radius: 6px !important;
            font-size: 12.5px !important;
            font-weight: 600 !important;
            cursor: pointer !important;
            text-decoration: none !important;
            border: 1px solid rgba(255, 255, 255, 0.22) !important;
            transition: background 0.15s ease, opacity 0.15s ease !important;
            line-height: 1 !important;
        }

        header.topbar .hdr-btn-new {
            background: #1976d2 !important;
            color: #ffffff !important;
            border-color: #3b82f6 !important;
        }

        header.topbar .hdr-btn-new:hover {
            background: #1565c0 !important;
        }

        header.topbar .hdr-btn-save {
            background: #16a34a !important;
            color: #ffffff !important;
            border-color: #22c55e !important;
        }

        header.topbar .hdr-btn-save:hover:not(:disabled) {
            background: #15803d !important;
        }

        header.topbar .hdr-btn-delete {
            background: #dc2626 !important;
            color: #ffffff !important;
            border-color: #ef4444 !important;
        }

        header.topbar .hdr-btn-delete:hover:not(:disabled) {
            background: #b91c1c !important;
        }

        header.topbar .hdr-btn:disabled,
        header.topbar .hdr-btn.is-disabled {
            opacity: 0.42 !important;
            cursor: not-allowed !important;
            pointer-events: none !important;
        }

        header.topbar .hdr-new-dropdown {
            position: relative !important;
            display: inline-block !important;
        }

        header.topbar .hdr-new-dropdown > summary {
            list-style: none !important;
        }

        header.topbar .hdr-new-dropdown > summary::-webkit-details-marker {
            display: none !important;
        }

        header.topbar .hdr-new-menu {
            position: absolute !important;
            left: 0 !important;
            top: calc(100% + 8px) !important;
            min-width: 210px !important;
            max-height: 360px !important;
            overflow-y: auto !important;
            padding: 6px !important;
            background: #ffffff !important;
            color: #1e293b !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 9px !important;
            box-shadow: 0 12px 28px rgba(15, 23, 42, 0.22) !important;
            z-index: 1300 !important;
        }

        header.topbar .hdr-new-menu a {
            display: flex !important;
            align-items: center !important;
            padding: 7px 10px !important;
            border-radius: 6px !important;
            color: #1e293b !important;
            text-decoration: none !important;
            font-size: 13px !important;
            font-weight: 500 !important;
        }

        header.topbar .hdr-new-menu a:hover {
            background: #eff6ff !important;
            color: #1d4ed8 !important;
        }

    
        /* --- Elevated System-Wide Form Layout & Controls --- */
        main.main-content .form-card,
        main.main-content form.card {
            max-width: 1060px !important;
            background: #ffffff !important;
            border: 1px solid #dce3ec !important;
            border-radius: 12px !important;
            padding: 24px 28px !important;
            box-shadow: 0 4px 16px rgba(15, 23, 42, 0.05) !important;
        }

        main.main-content .form-grid {
            display: grid !important;
            grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
            gap: 18px 24px !important;
        }

        main.main-content .form-group {
            display: flex !important;
            flex-direction: column !important;
            gap: 6px !important;
        }

        main.main-content .form-group.span-2 {
            grid-column: 1 / -1 !important;
        }

        main.main-content .form-group label {
            font-size: 12.5px !important;
            font-weight: 700 !important;
            color: #334155 !important;
            letter-spacing: 0.01em !important;
            margin: 0 !important;
        }

        main.main-content .form-group .req {
            color: #dc2626 !important;
            margin-left: 2px !important;
        }

        main.main-content .form-group input:not([type="checkbox"]):not([type="radio"]),
        main.main-content .form-group select,
        main.main-content .form-group textarea {
            width: 100% !important;
            min-height: 38px !important;
            padding: 8px 12px !important;
            margin: 0 !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 8px !important;
            background: #f8fafc !important;
            color: #0f172a !important;
            font-size: 13.5px !important;
            transition: border-color 0.15s ease, background 0.15s ease, box-shadow 0.15s ease !important;
        }

        main.main-content .form-group select[multiple] {
            min-height: 105px !important;
            padding: 6px !important;
        }

        main.main-content .form-group textarea {
            min-height: 84px !important;
            resize: vertical !important;
        }

        main.main-content .form-group input:focus,
        main.main-content .form-group select:focus,
        main.main-content .form-group textarea:focus {
            background: #ffffff !important;
            border-color: #1976d2 !important;
            box-shadow: 0 0 0 3px rgba(25, 118, 210, 0.15) !important;
            outline: none !important;
        }

        main.main-content .form-group input:disabled,
        main.main-content .form-group select:disabled {
            background: #e2e8f0 !important;
            color: #64748b !important;
            cursor: not-allowed !important;
        }

        main.main-content .help-text {
            font-size: 11.5px !important;
            color: #64748b !important;
            margin-top: 2px !important;
        }

        main.main-content .field-error {
            font-size: 12px !important;
            font-weight: 600 !important;
            color: #dc2626 !important;
        }

        main.main-content .form-actions {
            margin-top: 22px !important;
            padding-top: 16px !important;
            border-top: 1px solid #e2e8f0 !important;
            display: flex !important;
            align-items: center !important;
            gap: 10px !important;
        }

        /* Crisp active/disabled states for Header Save & Delete */
        header.topbar .hdr-btn-save:not(:disabled) {
            background: #16a34a !important;
            border-color: #22c55e !important;
            color: #ffffff !important;
            opacity: 1 !important;
            box-shadow: 0 2px 6px rgba(22, 163, 74, 0.35) !important;
        }

        header.topbar .hdr-btn-delete:not(.is-disabled) {
            background: #dc2626 !important;
            border-color: #ef4444 !important;
            color: #ffffff !important;
            opacity: 1 !important;
            pointer-events: auto !important;
            box-shadow: 0 2px 6px rgba(220, 38, 38, 0.35) !important;
        }

        @media (max-width: 768px) {
            main.main-content .form-grid {
                grid-template-columns: 1fr !important;
            }
        }

    
        /* --- Explicit Active State Overrides for Header Save & Delete --- */
        header.topbar .hdr-btn.is-active {
            opacity: 1 !important;
            pointer-events: auto !important;
            cursor: pointer !important;
        }
        header.topbar .hdr-btn-save.is-active {
            background: #16a34a !important;
            background-image: none !important;
            border-color: #22c55e !important;
            color: #ffffff !important;
            box-shadow: 0 2px 6px rgba(22, 163, 74, 0.35) !important;
        }
        header.topbar .hdr-btn-save.is-active:hover {
            background: #15803d !important;
        }
        header.topbar .hdr-btn-delete.is-active {
            background: #dc2626 !important;
            background-image: none !important;
            border-color: #ef4444 !important;
            color: #ffffff !important;
            box-shadow: 0 2px 6px rgba(220, 38, 38, 0.35) !important;
        }
        header.topbar .hdr-btn-delete.is-active:hover {
            background: #b91c1c !important;
        }

    
        /* --- Real-Time Searchable Dropdowns --- */
        .af-select-wrap {
            position: relative !important;
            display: flex !important;
            flex-direction: column !important;
            width: 100% !important;
        }
        .af-select-search {
            width: 100% !important;
            height: 32px !important;
            min-height: 32px !important;
            padding: 4px 10px !important;
            margin-bottom: 4px !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 6px !important;
            background: #ffffff !important;
            color: #0f172a !important;
            font-size: 12.5px !important;
            box-shadow: none !important;
        }
        .af-select-search:focus {
            border-color: #1976d2 !important;
            box-shadow: 0 0 0 2px rgba(25, 118, 210, 0.15) !important;
            outline: none !important;
        }
        .af-org-search {
            width: 100% !important;
            height: 32px !important;
            min-height: 32px !important;
            padding: 5px 9px !important;
            margin-bottom: 6px !important;
            border: 1px solid #cbd5e1 !important;
            border-radius: 6px !important;
            font-size: 12.5px !important;
            color: #0f172a !important;
            background: #f8fafc !important;
        }

    
        /* --- Full-Height Navigation Pane Starting at Top-Left --- */
        aside#nav {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            bottom: 0 !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
            height: 100vh !important;
            min-height: 100vh !important;
            padding-top: 0 !important;
            background: #ffffff !important;
            border-right: 1px solid #dce3ec !important;
            z-index: 1050 !important;
        }

        aside#nav .nav-brand-top {
            height: 54px !important;
            min-height: 54px !important;
            background: #123254 !important;
            color: #ffffff !important;
            display: flex !important;
            align-items: center !important;
            gap: 10px !important;
            padding: 0 16px !important;
            margin: 0 0 10px 0 !important;
            border-bottom: 1px solid #0b223b !important;
            border-radius: 0 !important;
            text-decoration: none !important;
            font-size: 18px !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
        }

        aside#nav .nav-brand-top:hover {
            background: #163b63 !important;
            color: #ffffff !important;
        }

        aside#nav .nav-brand-top img {
            width: 24px !important;
            height: 24px !important;
            display: block !important;
        }

        header.topbar {
            position: sticky !important;
            top: 0 !important;
            left: 245px !important;
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            transition: margin-left 0.2s ease, width 0.2s ease !important;
        }

        .app-layout {
            display: block !important;
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            min-height: calc(100vh - 54px) !important;
            transition: margin-left 0.2s ease, width 0.2s ease !important;
        }

        main.main-content {
            width: 100% !important;
            margin: 0 !important;
        }

        /* When sidebar is collapsed, expand topbar and main workspace to full width */
        body.sidebar-collapsed aside#nav {
            display: none !important;
        }

        body.sidebar-collapsed header.topbar,
        body.sidebar-collapsed .app-layout {
            margin-left: 0 !important;
            left: 0 !important;
            width: 100% !important;
        }

        @media (max-width: 768px) {
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
                max-width: 215px !important;
            }
            header.topbar,
            .app-layout {
                margin-left: 215px !important;
                left: 215px !important;
                width: calc(100% - 215px) !important;
            }
            body.sidebar-collapsed header.topbar,
            body.sidebar-collapsed .app-layout {
                margin-left: 0 !important;
                left: 0 !important;
                width: 100% !important;
            }
        }

    
        /* --- Topbar Full-Width with Brand Before + New, Sidebar Below --- */
        header.topbar {
            position: sticky !important;
            top: 0 !important;
            left: 0 !important;
            margin-left: 0 !important;
            width: 100% !important;
            z-index: 1100 !important;
        }

        aside#nav {
            position: fixed !important;
            top: 54px !important;
            left: 0 !important;
            bottom: 0 !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
            height: calc(100vh - 54px) !important;
            min-height: calc(100vh - 54px) !important;
            padding-top: 12px !important;
            z-index: 1050 !important;
        }

        .app-layout {
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            min-height: calc(100vh - 54px) !important;
        }

        body.sidebar-collapsed aside#nav {
            display: none !important;
        }

        body.sidebar-collapsed .app-layout {
            margin-left: 0 !important;
            width: 100% !important;
        }

        @media (max-width: 768px) {
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
                max-width: 215px !important;
            }
            .app-layout {
                margin-left: 215px !important;
                width: calc(100% - 215px) !important;
            }
            body.sidebar-collapsed .app-layout {
                margin-left: 0 !important;
                width: 100% !important;
            }
        }

    
        /* --- Topbar Sidebar Toggle & Full Collapse Rules --- */
        header.topbar #sidebarToggle {
            display: inline-grid !important;
            place-items: center !important;
            width: 30px !important;
            height: 30px !important;
            min-height: 30px !important;
            padding: 0 !important;
            margin: 0 2px 0 4px !important;
            background: rgba(255, 255, 255, 0.1) !important;
            border: 1px solid rgba(255, 255, 255, 0.24) !important;
            border-radius: 6px !important;
            color: #ffffff !important;
            font-size: 16px !important;
            line-height: 1 !important;
            cursor: pointer !important;
            flex-shrink: 0 !important;
        }

        header.topbar #sidebarToggle:hover {
            background: rgba(255, 255, 255, 0.2) !important;
        }

        body.sidebar-collapsed aside#nav {
            display: none !important;
            width: 0 !important;
            min-width: 0 !important;
            overflow: hidden !important;
        }

        body.sidebar-collapsed .app-layout,
        body.sidebar-collapsed .workspace {
            margin-left: 0 !important;
            width: 100% !important;
        }

    
        /* --- Topbar Full-Width with Brand Before + New, Sidebar Below --- */
        header.topbar {
            position: sticky !important;
            top: 0 !important;
            left: 0 !important;
            margin-left: 0 !important;
            width: 100% !important;
            z-index: 1100 !important;
        }

        aside#nav {
            position: fixed !important;
            top: 54px !important;
            left: 0 !important;
            bottom: 0 !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
            height: calc(100vh - 54px) !important;
            min-height: calc(100vh - 54px) !important;
            padding-top: 12px !important;
            z-index: 1050 !important;
        }

        .app-layout {
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            min-height: calc(100vh - 54px) !important;
        }

        body.sidebar-collapsed aside#nav {
            display: none !important;
        }

        body.sidebar-collapsed .app-layout {
            margin-left: 0 !important;
            width: 100% !important;
        }

        @media (max-width: 768px) {
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
                max-width: 215px !important;
            }
            .app-layout {
                margin-left: 215px !important;
                width: calc(100% - 215px) !important;
            }
            body.sidebar-collapsed .app-layout {
                margin-left: 0 !important;
                width: 100% !important;
            }
        }

    
        /* --- Always-Visible Left Navigation Pane & Restored Top-Left Brand --- */
        body.sidebar-collapsed aside#nav,
        aside#nav {
            display: flex !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
        }
        body.sidebar-collapsed .app-layout,
        .app-layout {
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
        }
        @media (max-width: 768px) {
            body.sidebar-collapsed aside#nav,
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
                max-width: 215px !important;
            }
            body.sidebar-collapsed .app-layout,
            .app-layout {
                margin-left: 215px !important;
                width: calc(100% - 215px) !important;
            }
        }

    
        /* --- Brand in Navigation Pane (top: 0) & Toggle Button Immediately Before + New --- */
        aside#nav {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            bottom: 0 !important;
            width: 245px !important;
            min-width: 245px !important;
            max-width: 245px !important;
            height: 100vh !important;
            min-height: 100vh !important;
            padding-top: 0 !important;
            background: #ffffff !important;
            border-right: 1px solid #dce3ec !important;
            z-index: 1150 !important;
            display: flex !important;
            flex-direction: column !important;
        }

        aside#nav .nav-brand-top {
            height: 54px !important;
            min-height: 54px !important;
            background: #123254 !important;
            color: #ffffff !important;
            display: flex !important;
            align-items: center !important;
            gap: 10px !important;
            padding: 0 16px !important;
            margin: 0 0 10px 0 !important;
            border-bottom: 1px solid #0b223b !important;
            border-radius: 0 !important;
            text-decoration: none !important;
            font-size: 18px !important;
            font-weight: 700 !important;
            letter-spacing: -0.01em !important;
            flex-shrink: 0 !important;
        }

        aside#nav .nav-brand-top:hover {
            background: #163b63 !important;
            color: #ffffff !important;
        }

        aside#nav .nav-brand-top img {
            width: 24px !important;
            height: 24px !important;
            display: block !important;
        }

        header.topbar {
            position: sticky !important;
            top: 0 !important;
            left: 245px !important;
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            z-index: 1100 !important;
            transition: margin-left 0.2s ease, width 0.2s ease, left 0.2s ease !important;
        }

        header.topbar #sidebarToggle {
            display: inline-grid !important;
            place-items: center !important;
            width: 30px !important;
            height: 30px !important;
            min-height: 30px !important;
            padding: 0 !important;
            margin: 0 4px 0 0 !important;
            background: rgba(255, 255, 255, 0.12) !important;
            border: 1px solid rgba(255, 255, 255, 0.26) !important;
            border-radius: 6px !important;
            color: #ffffff !important;
            font-size: 16px !important;
            line-height: 1 !important;
            cursor: pointer !important;
            flex-shrink: 0 !important;
        }

        header.topbar #sidebarToggle:hover {
            background: rgba(255, 255, 255, 0.22) !important;
        }

        .app-layout {
            display: block !important;
            margin-left: 245px !important;
            width: calc(100% - 245px) !important;
            min-height: calc(100vh - 54px) !important;
            transition: margin-left 0.2s ease, width 0.2s ease !important;
        }

        /* Collapsed state when « is clicked */
        body.sidebar-collapsed aside#nav {
            display: none !important;
            width: 0 !important;
            min-width: 0 !important;
        }

        body.sidebar-collapsed header.topbar {
            left: 0 !important;
            margin-left: 0 !important;
            width: 100% !important;
        }

        body.sidebar-collapsed .app-layout {
            margin-left: 0 !important;
            width: 100% !important;
        }

        @media (max-width: 768px) {
            aside#nav {
                width: 215px !important;
                min-width: 215px !important;
                max-width: 215px !important;
            }
            header.topbar {
                left: 215px !important;
                margin-left: 215px !important;
                width: calc(100% - 215px) !important;
            }
            .app-layout {
                margin-left: 215px !important;
                width: calc(100% - 215px) !important;
            }
            body.sidebar-collapsed header.topbar,
            body.sidebar-collapsed .app-layout {
                left: 0 !important;
                margin-left: 0 !important;
                width: 100% !important;
            }
        }

    
        /* --- Brand Side-by-Side in Nav Pane + Working Toggle, Save, and Delete --- */
        aside#nav .nav-brand-top {
            display: flex !important;
            flex-direction: row !important;
            align-items: center !important;
            justify-content: flex-start !important;
            gap: 10px !important;
            height: 54px !important;
            min-height: 54px !important;
            padding: 0 16px !important;
            background: #123254 !important;
            color: #ffffff !important;
            text-decoration: none !important;
            font-size: 18px !important;
            font-weight: 700 !important;
            white-space: nowrap !important;
        }
        aside#nav .nav-brand-top img {
            width: 26px !important;
            height: 26px !important;
            flex-shrink: 0 !important;
            display: inline-block !important;
        }
        aside#nav .nav-brand-top span {
            display: inline-block !important;
            color: #ffffff !important;
            line-height: 1 !important;
        }

        header.topbar #sidebarToggle {
            display: inline-flex !important;
            align-items: center !important;
            justify-content: center !important;
            width: 30px !important;
            height: 30px !important;
            min-height: 30px !important;
            padding: 0 !important;
            margin: 0 6px 0 0 !important;
            background: rgba(255, 255, 255, 0.14) !important;
            border: 1px solid rgba(255, 255, 255, 0.28) !important;
            border-radius: 6px !important;
            color: #ffffff !important;
            font-size: 16px !important;
            font-weight: 700 !important;
            cursor: pointer !important;
            pointer-events: auto !important;
            z-index: 1200 !important;
        }
        header.topbar #sidebarToggle:hover {
            background: rgba(255, 255, 255, 0.25) !important;
        }

        header.topbar .hdr-btn.is-active {
            opacity: 1 !important;
            pointer-events: auto !important;
            cursor: pointer !important;
        }
        header.topbar .hdr-btn-save.is-active {
            background: #16a34a !important;
            border-color: #22c55e !important;
            color: #ffffff !important;
        }
        header.topbar .hdr-btn-save.is-active:hover {
            background: #15803d !important;
        }
        header.topbar .hdr-btn-delete.is-active {
            background: #dc2626 !important;
            border-color: #ef4444 !important;
            color: #ffffff !important;
        }
        header.topbar .hdr-btn-delete.is-active:hover {
            background: #b91c1c !important;
        }

        body.sidebar-collapsed aside#nav {
            display: none !important;
            width: 0 !important;
            min-width: 0 !important;
        }
        body.sidebar-collapsed header.topbar {
            left: 0 !important;
            margin-left: 0 !important;
            width: 100% !important;
        }
        body.sidebar-collapsed .app-layout {
            margin-left: 0 !important;
            width: 100% !important;
        }

    
header.topbar .hdr-btn-upload { background: #0284c7 !important; color: #fff !important; border-color: #38bdf8 !important; }
header.topbar .hdr-btn-upload:hover:not(.is-disabled) { background: #0369a1 !important; }
#afContextMenu { position: fixed; display: none; min-width: 215px; background: #fff; color: #0f172a; border: 1px solid #cbd5e1; border-radius: 8px; box-shadow: 0 12px 28px rgba(15,23,42,.24); padding: 6px; z-index: 99999; }
#afContextMenu button { display: flex; align-items: center; gap: 8px; width: 100%; padding: 8px 10px; border: 0; border-radius: 6px; background: transparent; color: #1e293b; font-size: 13px; font-weight: 600; text-align: left; cursor: pointer; }
#afContextMenu button:hover { background: #eff6ff; color: #1d4ed8; }


        /* --- Full Navigation Pane Collapse & 100% Workspace Expansion --- */
        body.sidebar-collapsed aside#nav,
        body.sidebar-collapsed #nav {
            display: none !important;
            width: 0 !important;
            min-width: 0 !important;
            max-width: 0 !important;
            overflow: hidden !important;
            border: 0 !important;
        }

        body.sidebar-collapsed header.topbar {
            left: 0 !important;
            margin-left: 0 !important;
            width: 100% !important;
            max-width: 100% !important;
        }

        body.sidebar-collapsed .app-layout,
        body.sidebar-collapsed .workspace,
        body.sidebar-collapsed main.main-content {
            margin-left: 0 !important;
            padding-left: 20px !important;
            width: 100% !important;
            max-width: 100% !important;
        }

    
        /* --- Global Data Validation & Active Header Save/Delete Styles --- */
        header.topbar #hdrSaveBtn.is-active {
            background: #16a34a !important;
            border-color: #22c55e !important;
            color: #ffffff !important;
            opacity: 1 !important;
            pointer-events: auto !important;
            cursor: pointer !important;
        }
        header.topbar #hdrSaveBtn.is-active:hover { background: #15803d !important; }

        header.topbar #hdrDeleteBtn.is-active {
            background: #dc2626 !important;
            border-color: #ef4444 !important;
            color: #ffffff !important;
            opacity: 1 !important;
            pointer-events: auto !important;
            cursor: pointer !important;
        }
        header.topbar #hdrDeleteBtn.is-active:hover { background: #b91c1c !important; }

        .af-val-banner {
            background: #fef2f2;
            border: 1px solid #fecaca;
            border-left: 4px solid #dc2626;
            color: #991b1b;
            padding: 12px 16px;
            border-radius: 8px;
            margin-bottom: 16px;
            font-size: 13.5px;
            font-weight: 600;
        }
        .af-val-banner ul { margin: 6px 0 0 18px; padding: 0; font-weight: 500; }
        .af-field-invalid {
            border-color: #dc2626 !important;
            background: #fff5f5 !important;
            box-shadow: 0 0 0 3px rgba(220, 38, 38, 0.14) !important;
        }
        .af-inline-err {
            color: #dc2626;
            font-size: 12px;
            font-weight: 600;
            margin-top: 4px;
            display: block;
        }

    </style>

    {% block extra_head %}{% endblock %}
</head>
<body class="apexfleet-app">

<header class="topbar">
    <div class="topbar-left">
        <button type="button" id="sidebarToggle" onclick="window.afToggleNav(event)" aria-label="Toggle navigation" title="Collapse / Expand Navigation">«</button>
        {% if request.user.is_authenticated and request.path != '/' %}
        <div class="header-crud-actions">
            {% if not request.is_all_orgs and request.perms.can_create %}
            <a href="#" id="hdrNewBtn" onclick="window.afOpenNew(event)" class="hdr-btn hdr-btn-new is-active" title="Add Record to Current Module">+ New</a>
            {% else %}
            <button type="button" class="hdr-btn hdr-btn-new is-disabled" disabled>+ New</button>
            {% endif %}

            <button type="button" id="hdrSaveBtn" onclick="window.afSaveForm(event)" class="hdr-btn hdr-btn-save" disabled title="Save Active Form">Save</button>
            <a href="#" id="hdrDeleteBtn" onclick="window.afDeleteRecord(event)" class="hdr-btn hdr-btn-delete is-disabled" aria-disabled="true" title="Delete Current Record">Delete</a>

            {% if not request.is_all_orgs and request.perms.can_create %}
            <a href="#" id="hdrUploadBtn" onclick="window.afOpenUpload(event)" class="hdr-btn hdr-btn-upload is-active" title="Batch Upload to Current Module">⬆ Upload</a>
            {% else %}
            <button type="button" class="hdr-btn hdr-btn-upload is-disabled" disabled>⬆ Upload</button>
            {% endif %}
        </div>
        {% endif %}
    </div>
    <div class="topbar-title">
        {% block header_title %}{{ title|default:"ApexFleet" }}{% endblock %}
    </div>

    <div class="topbar-right">
        {% if request.user.is_authenticated %}
            {% if request.user.is_superuser or request.can_switch_org %}
            <details class="org-dropdown">
                <summary>
                    {% if request.is_all_orgs %}
                        All Organizations
                    {% elif request.org %}
                        {{ request.org.name }}
                    {% else %}
                        Select Organization
                    {% endif %}
                    ▾
                </summary>
                <form method="post" action="{% url 'switch_organization' %}" class="org-dropdown-menu" data-no-submit-lock="true">
                    {% csrf_token %}
                    {% if request.user.is_superuser %}
                    <button type="submit" name="organization_id" value="all" class="org-dropdown-item {% if request.is_all_orgs %}active{% endif %}">
                        All Organizations
                    </button>
                    {% endif %}
                    {% for o in request.all_orgs %}
                    <button type="submit" name="organization_id" value="{{ o.pk }}" class="org-dropdown-item {% if not request.is_all_orgs and request.org.pk == o.pk %}active{% endif %}">
                        {{ o.name }}
                    </button>
                    {% endfor %}
                </form>
            </details>
            {% elif request.org %}
                <span>{{ request.org.name }}</span>
            {% endif %}

            <details class="org-dropdown">
                <summary class="user-summary">
                    <span class="user-avatar">{{ request.user.username|slice:":1"|upper }}</span>
                    <span>
                        <span style="display:block;font-size:12px;font-weight:600;">
                            {{ request.user.get_full_name|default:request.user.username }}
                        </span>
                        <span style="display:block;font-size:10px;color:#cbd5e1;">
                            {% if request.user.is_superuser %}System Admin{% else %}Operator{% endif %}
                        </span>
                    </span>
                </summary>
                <div class="org-dropdown-menu">
                    {% if request.user.is_staff %}
                    <a href="{% url 'admin:index' %}" class="org-dropdown-item">Admin &amp; Settings</a>
                    {% endif %}
                    {% if request.user.is_superuser %}
                    <a href="{% url 'admin:fleet_navigationitem_changelist' %}" class="org-dropdown-item">Organize Modules</a>
                    {% endif %}
                    <form method="post" action="{% url 'logout' %}">
                        {% csrf_token %}
                        <button type="submit" class="org-dropdown-item" style="color:#dc2626;">Sign Out</button>
                    </form>
                </div>
            </details>
        {% endif %}
    </div>
</header>

<div class="app-layout">
    {% if request.user.is_authenticated %}
    <aside id="nav">
        <a href="{% url 'dashboard' %}" class="nav-brand-top" style="display:flex;flex-direction:row;align-items:center;justify-content:flex-start;gap:10px;height:54px;padding:0 16px;background:#123254;color:#ffffff;text-decoration:none;font-size:18px;font-weight:700;white-space:nowrap;"><img src="{% static 'img/apexfleet-icon.svg' %}" alt="ApexFleet" style="width:26px;height:26px;flex-shrink:0;display:inline-block;"><span style="display:inline-block;line-height:1;">ApexFleet</span></a>

        <div class="nav-search-wrap">
            <input type="search"
                   id="moduleNavSearch"
                   data-search-url="{% url 'live_search' %}"
                   placeholder="Global search (modules & records)..."
                   autocomplete="off">
            <button type="button" id="navSearchClear" aria-label="Clear search">&times;</button>
            <div id="globalLiveResults"></div>
        </div>

        <a href="{% url 'dashboard' %}" class="nav-link {% if request.path == '/' %}nav-selected{% endif %}">
            <span class="nav-mod-icon">▦</span>
            <span>Dashboard</span>
        </a>

        {% for grp in request.nav_groups %}
        <details class="nav-group {% if grp.has_active %}has-active{% endif %}" data-group-key="{{ grp.key }}" {% if grp.has_active %}open{% endif %}>
            <summary>
                <span class="nav-mod-icon">
                    {% if grp.key == "assets" %}◈{% elif grp.key == "safety" %}✓{% elif grp.key == "operations" %}⇄{% else %}▦{% endif %}
                </span>
                <span>{{ grp.title }}</span>
            </summary>

            <div class="flyout">
                {% for it in grp.items %}
                <a href="{{ it.url_path }}"
                   class="{% if it.url_path != '/' and it.url_path in request.path %}active{% endif %}">
                    {{ it.label }}
                </a>
                {% endfor %}
            </div>
        </details>
        {% endfor %}
    </aside>
    {% endif %}

    <main class="main-content">
        {% if messages %}
        <div class="messages">
            {% for message in messages %}
            <div class="message">{{ message }}</div>
            {% endfor %}
        </div>
        {% endif %}

        {% block content %}{% endblock %}
    </main>
</div>
<script src="{% static 'js/app.js' %}?v=20261119.orgswitch1" defer></script>
  {% block extra_js %}{% endblock %}
<script>document.addEventListener('DOMContentLoaded', function() {

    // Wire top-left Header Save & Delete buttons to the active page content
    const hdrSaveBtn = document.getElementById("hdrSaveBtn");
    const hdrDeleteBtn = document.getElementById("hdrDeleteBtn");
    const mainArea = document.querySelector("main.main-content, main");

    if (hdrSaveBtn) {
        const forms = Array.from(document.querySelectorAll("main form, .main-content form"));
        const targetForm = forms.find((f) => (f.getAttribute("method") || "").toLowerCase() === "post" && !f.action.includes("logout"));
        if (targetForm) {
            hdrSaveBtn.disabled = false;
            hdrSaveBtn.classList.remove("is-disabled");
            hdrSaveBtn.addEventListener("click", function () {
                if (typeof targetForm.requestSubmit === "function") {
                    targetForm.requestSubmit();
                } else {
                    targetForm.submit();
                }
            });
        }
    }

    if (hdrDeleteBtn && mainArea) {
        const pageDeleteLink = mainArea.querySelector("a[href*='/delete/']");
        if (pageDeleteLink) {
            hdrDeleteBtn.href = pageDeleteLink.getAttribute("href");
            hdrDeleteBtn.classList.remove("is-disabled");
            hdrDeleteBtn.removeAttribute("aria-disabled");
        }
    }

    document.addEventListener("click", function (event) {
        document.querySelectorAll("details.hdr-new-dropdown[open]").forEach(function (dd) {
            if (!dd.contains(event.target)) {
                dd.removeAttribute("open");
            }
        });
    });

});</script>

<div id="afContextMenu"><button type="button" onclick="window.afExportExcel()">📊 Export to Excel (.xls)</button></div>
<script src="/static/js/apexfleet_shell.js?v=1"></script>
</body></html>';
        var a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([html], { type: "application/vnd.ms-excel" })); a.download = "ApexFleet_Export_" + new Date().toISOString().slice(0, 10) + ".xls"; a.click();
    };
    document.addEventListener("DOMContentLoaded", function () {
        try { setNavCollapsed(localStorage.getItem("af_nav_c") === "1"); } catch (err) { setNavCollapsed(false); }
        var sb = document.getElementById("hdrSaveBtn"), f = findForm();
        if (sb && f) { sb.disabled = false; sb.removeAttribute("disabled"); sb.classList.remove("is-disabled"); sb.classList.add("is-active"); sb.onclick = window.afSaveForm; f.setAttribute("novalidate", "novalidate"); f.addEventListener("submit", function (ev) { if (!validateForm(f)) { ev.preventDefault(); ev.stopPropagation(); } }); }
        var db = document.getElementById("hdrDeleteBtn"), d = findDel();
        if (db && d) { if (d.type === "link") db.setAttribute("href", d.href); db.classList.remove("is-disabled"); db.classList.add("is-active"); db.removeAttribute("aria-disabled"); db.onclick = window.afDeleteRecord; }
        var cm = document.getElementById("afContextMenu");
        document.addEventListener("contextmenu", function (e) { if (!cm || e.target.closest("input, textarea, select")) return; if (window.afGetDataRows().length > 1) { e.preventDefault(); cm.style.display = "block"; cm.style.left = Math.min(e.clientX, window.innerWidth - 225) + "px"; cm.style.top = Math.min(e.clientY, window.innerHeight - 60) + "px"; } else cm.style.display = "none"; });
        document.addEventListener("click", function (e) { if (cm && !cm.contains(e.target)) cm.style.display = "none"; });
    });
})();
</script>

</body></html>
```

### `templates/admin/base_site.html`
```html
{% extends "admin/base.html" %}
{% load static %}

{% block title %}{{ title }} | ApexFleet Admin<script src="{% static 'js/app.js' %}?v=20261119.3" defer></script>
{% endblock %}

{% block extrastyle %}
{{ block.super }}
<style>
  :root {
    --primary: #112846;
    --secondary: #1b3b66;
    --accent: #e87722;
    --primary-fg: #ffffff;
    --header-color: #ffffff;
    --header-bg: #112846;
    --breadcrumbs-bg: #1b3b66;
    --link-fg: #1d4ed8;
    --link-hover-color: #e87722;
    --button-bg: #e87722;
    --button-hover-bg: #cf6312;
    --default-button-bg: #112846;
    --default-button-hover-bg: #1b3b66;
  }
  body { font-family: system-ui, -apple-system, sans-serif; background: #f1f5f9; }
  #header { padding: 14px 28px; box-shadow: 0 2px 10px rgba(15, 23, 42, 0.15); }
  #branding h1 { font-weight: 800; font-size: 20px; letter-spacing: -0.01em; display: flex; align-items: center; gap: 10px; }
  .brand-pill { background: #e87722; color: #fff; font-size: 11px; padding: 3px 8px; border-radius: 99px; font-weight: 700; text-transform: uppercase; }
  .back-workspace { background: rgba(255,255,255,0.14); color: #fff !important; padding: 5px 12px; border-radius: 6px; text-decoration: none; font-weight: 600; margin-right: 10px; }
  .back-workspace:hover { background: #e87722; }
  .module { border-radius: 10px; overflow: hidden; border: 1px solid #e2e8f0; box-shadow: 0 1px 3px rgba(15, 23, 42, 0.05); margin-bottom: 20px; background: #fff; }
  .module caption, .module h2 { background: #112846; font-weight: 700; font-size: 12px; letter-spacing: 0.05em; padding: 11px 14px; }
  #content-related { border-radius: 10px; border: 1px solid #e2e8f0; background: #fff; }
  .button, input[type=submit], input[type=button], .submit-row input { border-radius: 7px; font-weight: 600; padding: 9px 15px; }
</style>
{% endblock %}

{% block branding %}
<div id="site-name">
  <a href="{% url 'admin:index' %}" style="display:flex;align-items:center;gap:10px;text-decoration:none;color:#fff;">
    <span style="width:10px;height:10px;border-radius:50%;background:#e87722;display:inline-block;"></span>
    <strong>ApexFleet</strong>
    <span class="brand-pill">System Admin</span>
  </a>
</div>
{% endblock %}

{% block userlinks %}
  <a href="{% url 'dashboard' %}" class="back-workspace">Fleet Workspace</a>
  {{ block.super }}
{% endblock %}

```

### `templates/admin/index.html`
```html
{% extends "admin/index.html" %}

{% block content %}
<style>
  #content-main .module { border-radius: 8px; overflow: hidden; margin-bottom: 12px; border: 1px solid #cbd5e1; background: #fff; }
  #content-main details.admin-module-dropdown > summary {
    list-style: none; cursor: pointer; background: #193b64; color: #fff;
    padding: 11px 16px; font-weight: 700; font-size: 13px; letter-spacing: 0.04em;
    text-transform: uppercase; display: flex; align-items: center; justify-content: space-between;
  }
  #content-main details.admin-module-dropdown > summary::-webkit-details-marker { display: none; }
  #content-main details.admin-module-dropdown > summary:hover { background: #102f54; }
  #content-main details.admin-module-dropdown > summary::after { content: "▸"; font-size: 15px; transition: transform 0.15s ease; }
  #content-main details.admin-module-dropdown[open] > summary::after { transform: rotate(90deg); }
  #content-main details.admin-module-dropdown table { width: 100%; margin: 0; }
</style>

<div style="margin-bottom: 16px; max-width: 520px;">
  <input
    type="search"
    id="adminIndexSearch"
    placeholder="Search admin modules & models (e.g. Tyres, Workshops, Roles, Vehicles)..."
    style="width: 100%; padding: 10px 14px; border: 1px solid #cbd5e1; border-radius: 8px; font-size: 14px; background: #fff;"
  >
</div>

{{ block.super }}
{% endblock %}

```

### `templates/fleet/_audit_trail.html`
```html
{% if audit_logs is not None %}
<div class="doc-section-title">Audit Trail</div>
<table class="doc-table">
  <thead>
    <tr>
      <th>Timestamp</th>
      <th>Action</th>
      <th>User</th>
      <th>Details</th>
    </tr>
  </thead>
  <tbody>
    {% for a in audit_logs %}
      <tr>
        <td>{{ a.occurred_at|date:"Y-m-d H:i:s" }}</td>
        <td><span class="tag">{{ a.action }}</span></td>
        <td>{{ a.actor_user.username|default:"System" }}</td>
        <td style="font-size:12.5px; color:var(--muted);">
          {% if a.action == "STATUS_CHANGE" %}
            {{ a.old_values.status }} → <strong>{{ a.new_values.status }}</strong>{% if a.new_values.note %} ({{ a.new_values.note }}){% endif %}
          {% elif a.action == "CREATE" %}
            Created record
          {% elif a.action == "UPDATE" %}
            Updated record fields
          {% else %}
            {{ a.action }}
          {% endif %}
        </td>
      </tr>
    {% empty %}
      <tr><td colspan="4" style="color:var(--muted);">No audit entries recorded for this record yet.</td></tr>
    {% endfor %}
  </tbody>
</table>
{% endif %}

```

### `templates/fleet/_status_timeline.html`
```html
{% load status_tags %}
{% if status_history is not None %}
<h3 style="margin-top:24px; border-bottom:1px solid var(--border); padding-bottom:6px;">Status Progress Timeline</h3>
<table>
  <thead><tr><th>Timestamp</th><th>Transition</th><th>Updated By</th><th>Note</th></tr></thead>
  <tbody>
    {% for h in status_history %}
      <tr>
        <td>{{ h.created_at|date:"Y-m-d H:i" }}</td>
        <td><span class="tag {{ h.from_status|status_badge }}">{{ h.from_status|default:"Created" }}</span> → <span class="tag {{ h.to_status|status_badge }}">{{ h.to_status }}</span></td>
        <td>{{ h.changed_by.username|default:"System" }}</td>
        <td>{{ h.note|default:"—" }}</td>
      </tr>
    {% empty %}
      <tr><td colspan="4" style="color:var(--muted);">Initial status: <strong>{{ obj.status }}</strong> (no transitions recorded yet).</td></tr>
    {% endfor %}
  </tbody>
</table>
{% endif %}

```

### `templates/fleet/_status_tracker.html`
```html
{% if status_steps %}
<div class="progress-box">
  <div class="progress-steps">
    {% for st_name, st_state in status_steps %}
      <div class="step-pill {{ st_state }}"><span class="step-num">{{ forloop.counter }}</span> {{ st_name }}</div>
    {% endfor %}
  </div>
  <form method="post" action="{% url 'advance_status' kind obj.pk %}" class="status-controls no-print">
    {% csrf_token %}
    {% if next_status %}
      <button type="submit" name="to_status" value="{{ next_status }}" class="button">Advance to {{ next_status }}</button>
    {% endif %}
    <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap; margin-left:auto;">
      <input type="text" name="status_note" placeholder="Optional note..." style="width:200px; margin-top:0; padding:8px 10px;">
      <select name="to_status" style="width:auto; margin-top:0; padding:8px 10px;">
        {% for val, lbl in status_choices %}<option value="{{ val }}" {% if obj.status == val %}selected{% endif %}>{{ lbl }}</option>{% endfor %}
      </select>
      <button type="submit" class="button secondary">Update</button>
    </div>
  </form>
</div>
{% endif %}

```

### `templates/fleet/batch_upload.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  <div class="action-group">
    <a class="button secondary" href="{% url 'batch_sample_csv' kind %}">Download Sample CSV</a>
    </div>
</div>

<div class="card form">
  {% if error %}
    <div class="alert-error">{{ error }}</div>
  {% endif %}

  <p>Upload a UTF-8 CSV file with the following columns:</p>
  <p><code>{{ headers|join:", " }}</code></p>

  <form method="post" enctype="multipart/form-data">
    {% csrf_token %}
    <label for="id_csv_file">Select CSV File</label>
    <input type="file" name="csv_file" id="id_csv_file" accept=".csv,text/csv" required>
    <div style="margin-top: 16px;">
      <button type="submit">Import Records</button>
    </div>
  </form>
</div>
{% endblock %}

```

### `templates/fleet/confirm_delete.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  </div>

<div class="card form-card" style="max-width: 640px; border-left: 4px solid #dc2626;">
  <h3 style="margin-top: 0; color: #b91c1c;">Are you sure you want to delete this {{ singular_title }}?</h3>
  <p style="font-size: 15px;"><strong>{{ obj }}</strong></p>
  <p style="color: var(--muted); font-size: 13.5px;">
    This action permanently removes the record from <strong>{{ request.org.name }}</strong>.
    If this record is linked to work orders, inspections, journeys, or stock movements, deletion will be blocked automatically to protect audit history.
  </p>

  <form method="post" style="margin-top: 20px; display: flex; gap: 10px;">
    {% csrf_token %}
    <button type="submit" class="button" style="background: #dc2626;">Yes, Permanently Delete</button>
    <a href="{% url 'module_detail' kind obj.pk %}" class="button secondary">Cancel</a>
  </form>
</div>
{% endblock %}

```

### `templates/fleet/dashboard.html`
```html
{% extends 'base.html' %}
{% load status_tags %}
{% block header_title %}Dashboard{% endblock %}
{% block content %}
<!-- Top-Accented Split KPI Summary Cards -->
<div class="pro-kpi-grid">
  <a href="{% url 'module_list' 'maintenance' %}" class="pro-kpi-card accent-navy">
    <div class="pro-kpi-top">
      <span class="pro-kpi-title">Equipment Due</span>
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="1.8"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg>
    </div>
    <div class="pro-kpi-num">{{ due_total }}</div>
    <div class="pro-kpi-split">
      <span class="txt-red">{{ overdue_pm }} Overdue</span>
      <span class="split-div">|</span>
      <span class="txt-amber">{{ duesoon_pm }} Soon Due</span>
    </div>
  </a>

  <a href="{% url 'module_list' 'item' %}" class="pro-kpi-card accent-orange">
    <div class="pro-kpi-top">
      <span class="pro-kpi-title">Inventory Low</span>
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="1.8"><path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/><polyline points="3.27 6.96 12 12.01 20.73 6.96"/><line x1="12" y1="22.08" x2="12" y2="12"/></svg>
    </div>
    <div class="pro-kpi-num">{{ inv_low_total }}</div>
    <div class="pro-kpi-split">
      <span class="txt-red">{{ out_of_stock }} Out of Stock</span>
      <span class="split-div">|</span>
      <span class="txt-amber">{{ low_stock_cnt }} Low Stock</span>
    </div>
  </a>

  <a href="{% url 'module_list' 'driver' %}" class="pro-kpi-card accent-blue">
    <div class="pro-kpi-top">
      <span class="pro-kpi-title">Drivers Compliance</span>
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="1.8"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
    </div>
    <div class="pro-kpi-num">{{ drv_due_total }}</div>
    <div class="pro-kpi-split">
      <span class="txt-red">{{ expired_drv }} Expired</span>
      <span class="split-div">|</span>
      <span class="txt-amber">{{ expiring_drv }} Expiring Soon</span>
    </div>
  </a>

  <a href="{% url 'module_list' 'vehicle' %}" class="pro-kpi-card accent-green">
    <div class="pro-kpi-top">
      <span class="pro-kpi-title">Total Fleet</span>
      <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#94a3b8" stroke-width="1.8"><rect x="1" y="3" width="15" height="13"/><polygon points="16 8 20 8 23 11 23 16 16 16 16 8"/><circle cx="5.5" cy="18.5" r="2.5"/><circle cx="18.5" cy="18.5" r="2.5"/></svg>
    </div>
    <div class="pro-kpi-num">{{ vehicles }}</div>
    <div class="pro-kpi-split">
      <span class="txt-green">{{ drivers }} Active Drivers</span>
      <span class="split-div">|</span>
      <span class="txt-red">{{ unsafe }} Unsafe</span>
    </div>
  </a>
</div>

<!-- Main 2-Column Workspace: Actionable Queue (Left) + Visual Charts (Right) -->
<div class="pro-dash-cols">
  <!-- Left Column: Actionable Maintenance & Defect Queue -->
  <div class="card" style="padding: 18px;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px;">
      <h3 style="margin:0; font-size:15.5px;">Maintenance &amp; Defect Action Queue</h3>
      <a href="{% url 'module_list' 'workorder' %}" class="button secondary dashboard-queue-action">All Work Orders</a>
    </div>
    <div class="tablewrap">
      <table>
        <thead>
          <tr>
            <th>Unit #</th>
            <th>Due Status</th>
            <th class="dashboard-action-column">Action</th>
          </tr>
        </thead>
        <tbody>
          {% for q in due_queue %}
            <tr>
              <td>
                <a href="{% url 'module_detail' 'vehicle' q.vehicle.pk %}" class="link-btn">{{ q.vehicle.registration_no }}</a>
                <div style="font-size:12px; color:var(--muted);">{{ q.vehicle.make }} {{ q.vehicle.model }}</div>
              </td>
              <td>
                <span class="status-dot {% if q.is_urgent %}dot-red{% else %}dot-amber{% endif %}"></span>
                <span style="font-size:13px; font-weight:600;">{{ q.reason }}</span>
              </td>
              <td style="text-align:right;">
                {% if request.perms.can_create %}
                  <a href="{% url 'module_new' 'workorder' %}?vehicle={{ q.vehicle.pk }}" class="button dashboard-issue-wo">Issue WO</a>
                {% endif %}
              </td>
            </tr>
          {% empty %}
            <tr>
              <td colspan="3" style="text-align:center; padding:26px; color:var(--muted);">
                All vehicles are up to date on scheduled maintenance and defects.
              </td>
            </tr>
          {% endfor %}
        </tbody>
      </table>
    </div>
  </div>

  <!-- Right Column: Work Orders & Orders Donut Charts + 6-Month Spend Bar Chart -->
  <div style="display:flex; flex-direction:column; gap:18px;">
    <div class="pro-donut-pair">
      <div class="card" style="padding: 16px;">
        <h4 style="margin:0 0 12px; font-size:14px; color:#334155;">Work Orders</h4>
        <div class="donut-wrap">
          <div class="donut-ring" style="background: conic-gradient(#22c55e 0% {{ wo_open_pct }}%, #e87722 {{ wo_open_pct }}% 100%);">
            <div class="donut-hole">{{ wo_tot }}</div>
          </div>
          <div class="donut-legend">
            <div><span class="leg-box" style="background:#22c55e;"></span> {{ wo_open }} Open</div>
            <div><span class="leg-box" style="background:#e87722;"></span> {{ wo_prog }} In Progress</div>
          </div>
        </div>
      </div>

      <div class="card" style="padding: 16px;">
        <h4 style="margin:0 0 12px; font-size:14px; color:#334155;">Customer Orders</h4>
        <div class="donut-wrap">
          <div class="donut-ring" style="background: conic-gradient(#3b82f6 0% {{ ord_conf_pct }}%, #10b981 {{ ord_conf_pct }}% 100%);">
            <div class="donut-hole">{{ ord_tot }}</div>
          </div>
          <div class="donut-legend">
            <div><span class="leg-box" style="background:#3b82f6;"></span> {{ ord_conf }} Confirmed</div>
            <div><span class="leg-box" style="background:#10b981;"></span> {{ ord_disp }} Dispatched</div>
          </div>
        </div>
      </div>
    </div>

    <!-- 6-Month Fleet Spend Bar Chart -->
    <div class="card" style="padding: 18px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:14px;">
        <h4 style="margin:0; font-size:14.5px; color:#334155;">Monthly Fleet Cost (Fuel &amp; Maintenance)</h4>
        <a href="{% url 'reports' %}?type=fuel" class="button secondary dashboard-report-action">Full Report</a>
      </div>
      <div class="bar-chart">
        {% for b in monthly_bars %}
          <div class="bar-col">
            <div class="bar-val">{{ b.amount|fmt1 }}</div>
            <div class="bar-track">
              <div class="bar-fill" style="height: {{ b.height_pct }}%;"></div>
            </div>
            <div class="bar-lbl">{{ b.label }}</div>
          </div>
        {% endfor %}
      </div>
    </div>
  </div>
</div>
{% endblock %}

```

### `templates/fleet/detail.html`
```html
{% extends 'base.html' %}
{% load status_tags %}
{% block content %}
<div class="print-report">
<div class="heading no-print">
  
  <div class="action-group">
    {% if kind == 'vehicle' %}
      <a class="button secondary" href="{% url 'vehicle_certificates' obj.pk %}">Certificates</a>
    {% endif %}
    {% if kind == 'driver' %}
      <a class="button secondary" href="{% url 'driver_certificates' obj.pk %}">Certificates</a>
    {% endif %}
    {% if obj.editable|default_if_none:True %}
      <a class="button secondary " href="{% url 'module_edit' kind obj.pk %}" aria-label="Edit">EDIT</a>
    {% endif %}
    {% if request.user.is_superuser or request.user.is_staff or request.perms.can_approve %}
      {% if obj.editable|default_if_none:True %}
        <a class="button secondary " href="{% url 'module_delete' kind obj.pk %}" style="background:#fee2e2; color:#b91c1c; border:1px solid #fecaca;" aria-label="Delete">DELETE</a>
      {% endif %}
    {% endif %}
    <button type="button" class="button " data-action="print" aria-label="Print / Save Pdf">PRINT / SAVE PDF</button>
  </div>
</div>

<div class="card print-sheet">
  <!-- Executive Document Letterhead -->
  <div class="doc-letterhead">
    <div class="doc-brand">
      <div class="doc-logo-row">
        <span class="doc-accent-bar"></span>
        <div>
          <div class="doc-app-name">ApexFleet</div>
          <div class="doc-org-name">{{ request.org.name|default:"Enterprise Fleet Operations" }}</div>
        </div>
      </div>
      <div class="doc-subtitle">FLEET &amp; LOGISTICS MANAGEMENT SYSTEM &bull; {{ title|upper }}</div>
    </div>

    <div class="doc-meta-box">
      <div class="doc-ref">{{ obj }}</div>
      {% if obj.status %}
        <div style="margin: 6px 0;">
          <span class="tag {{ obj.status|status_badge }}">{{ obj.status }}</span>
        </div>
      {% endif %}
      <div class="doc-timestamp">Generated: {% now "d M Y, H:i" %} EAT</div>
      <div class="doc-timestamp">By: {{ request.user.get_full_name|default:request.user.username }}</div>
    </div>
  </div>

  <!-- Interactive Status Tracker (Hidden when printing) -->
  <div class="no-print">
    {% include "fleet/_status_tracker.html" %}
  </div>

  <!-- Structured Record Details -->
  <div class="doc-section-title">Record Summary &amp; Specifications</div>
  <div class="detail-grid">
    {% for label, value in fields %}
      <div class="detail-item">
        <span class="detail-label">{{ label }}</span>
        <span class="detail-value">{{ value|default:"—" }}</span>
      </div>
    {% endfor %}
  </div>

  {% if inspection_results %}
    <div class="doc-section-title">DVIR Pre-Trip Safety Checklist Results</div>
    <table class="doc-table">
      <thead>
        <tr>
          <th style="width:42px;">#</th>
          <th>Inspection Item</th>
          <th style="width:110px;">Result</th>
          <th>Notes / Defect Comment</th>
        </tr>
      </thead>
      <tbody>
        {% for r in inspection_results %}
          <tr>
            <td>{{ r.item.display_order }}</td>
            <td>{{ r.item.label }}</td>
            <td><span class="tag {{ r.result|status_badge }}">{{ r.get_result_display }}</span></td>
            <td>{{ r.comment|default:"—" }}</td>
          </tr>
        {% endfor %}
      </tbody>
    </table>
  {% endif %}

  {% if safety_checks %}
    <div class="doc-section-title">Pre-Departure Driver Road Safety Verification ({{ obj.safety_score }}/8 Passed)</div>
    <table class="doc-table">
      <thead>
        <tr>
          <th style="width:42px;">#</th>
          <th>Road Safety Question</th>
          <th style="width:130px;">Verification</th>
        </tr>
      </thead>
      <tbody>
        {% for label, passed in safety_checks %}
          <tr>
            <td>{{ forloop.counter }}</td>
            <td>{{ label }}</td>
            <td>
              {% if passed %}
                <span class="tag badge-green">YES (Verified)</span>
              {% else %}
                <span class="tag badge-red">NO (Hold)</span>
              {% endif %}
            </td>
          </tr>
        {% endfor %}
      </tbody>
    </table>
  {% endif %}

  
  
  {% if vehicle_certs is not None %}
    <div class="doc-section-title">Vehicle Insurance &amp; Compliance Certificates</div>
    <table class="doc-table">
      <thead>
        <tr>
          <th>Certificate Type</th>
          <th>Policy / Ref No.</th>
          <th>Issuing Authority</th>
          <th>Issued</th>
          <th>Expiry Date</th>
        </tr>
      </thead>
      <tbody>
        {% for c in vehicle_certs %}
          <tr>
            <td><strong>{% if c.certificate_type == 'Other' and c.custom_title %}{{ c.custom_title }}{% else %}{{ c.get_certificate_type_display }}{% endif %}</strong></td>
            <td>{{ c.certificate_no }}</td>
            <td>{{ c.issuing_authority|default:"—" }}</td>
            <td>{{ c.issued_date|date:"Y-m-d"|default:"—" }}</td>
            <td>{{ c.expiry_date|date:"Y-m-d" }}</td>
          </tr>
        {% empty %}
          <tr><td colspan="5" style="color:var(--muted);">No vehicle certificates uploaded yet.</td></tr>
        {% endfor %}
      </tbody>
    </table>
  {% endif %}

  {% if driver_certs is not None %}
    <div class="doc-section-title">Driver Licences &amp; Compliance Certificates</div>
    <table class="doc-table">
      <thead>
        <tr>
          <th>Certificate Type</th>
          <th>Certificate No.</th>
          <th>Issuing Authority</th>
          <th>Issued</th>
          <th>Expiry Date</th>
        </tr>
      </thead>
      <tbody>
        {% for c in driver_certs %}
          <tr>
            <td><strong>{% if c.certificate_type == 'Other' and c.custom_title %}{{ c.custom_title }}{% else %}{{ c.get_certificate_type_display }}{% endif %}</strong></td>
            <td>{{ c.certificate_no }}</td>
            <td>{{ c.issuing_authority|default:"—" }}</td>
            <td>{{ c.issued_date|date:"Y-m-d"|default:"—" }}</td>
            <td>{{ c.expiry_date|date:"Y-m-d" }}</td>
          </tr>
        {% empty %}
          <tr><td colspan="5" style="color:var(--muted);">No additional certificates uploaded yet.</td></tr>
        {% endfor %}
      </tbody>
    </table>
  {% endif %}

  {% include "fleet/_status_timeline.html" %}
  {% include "fleet/_audit_trail.html" %}

  <!-- Formal Print Sign-Off Footer -->
  <div class="doc-signatures">
    <div class="sig-box">
      <div class="sig-line" style="display:flex; align-items:flex-end; padding-bottom:4px; font-weight:700; color:#112846; font-size:13.5px;">
        {{ request.user.get_full_name|default:request.user.username }}
      </div>
      <strong>Prepared / Submitted By</strong>
</div>
    <div class="sig-box">
      <div class="sig-line"></div>
      <strong>Verified By (Supervisor / Dispatcher)</strong>
      <small>Name, Signature &amp; Date</small>
    </div>
    <div class="sig-box">
      <div class="sig-line"></div>
      <strong>Approved / Official Stamp</strong>
      <small>ApexFleet Control Center</small>
    </div>
  </div>
</div>

</div>
{% endblock %}

```

### `templates/fleet/driver_certificates.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  
  <div class="action-group">
    <a class="button secondary " href="{% url 'module_detail' 'driver' driver.pk %}" aria-label="View Driver">VIEW DRIVER</a>
    <a class="button" href="{% url 'module_list' 'driver' %}">Done &amp; Finish</a>
  </div>
</div>

<!-- Add New Certificate Form -->
<form method="post" enctype="multipart/form-data" class="card form-card" style="max-width: 1020px; margin-bottom: 20px;">
  {% csrf_token %}
  <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:8px;">Add Licence or Safety Certificate</h3>
  <div class="form-grid">
    <div class="form-group">
      <label>Certificate Type <span class="req">*</span></label>
      <select name="certificate_type" required>
        {% for val, lbl in cert_types %}
          <option value="{{ val }}">{{ lbl }}</option>
        {% endfor %}
      </select>
    </div>

    <div class="form-group">
      <label>Certificate / Permit Number <span class="req">*</span></label>
      <input type="text" name="certificate_no" placeholder="e.g. DDC-UG-2026-441" required>
    </div>

    <div class="form-group">
      <label>Custom Title (if Other / Specific Course)</label>
      <input type="text" name="custom_title" placeholder="e.g. 4x4 Off-Road Defensive Driving">
    </div>

    <div class="form-group">
      <label>Issuing Authority / Medical Center</label>
      <input type="text" name="issuing_authority" placeholder="e.g. Ministry of Works / AA Uganda / IHK">
    </div>

    <div class="form-group">
      <label>Issue Date</label>
      <input type="date" name="issued_date">
    </div>

    <div class="form-group">
      <label>Expiry Date <span class="req">*</span></label>
      <input type="date" name="expiry_date" required>
    </div>

    <div class="form-group">
      <label>Upload Scanned Copy (PDF / JPG / PNG)</label>
      <input type="file" name="document_file" accept=".pdf,.jpg,.jpeg,.png">
    </div>

    <div class="form-group">
      <label>Remarks / Restrictions</label>
      <input type="text" name="notes" placeholder="e.g. Valid for Heavy Commercial & Passenger">
    </div>
  </div>

  <div class="form-actions">
    </div>
</form>

<!-- Recorded Certificates Table -->
<div class="card tablewrap" style="max-width: 1020px;">
  <h3 style="margin-top:0;">Recorded Certificates ({{ certs|length }})</h3>
  <table>
    <thead>
      <tr>
        <th>Certificate</th>
        <th>Number</th>
        <th>Issuing Authority</th>
        <th>Issued</th>
        <th>Expiry Date</th>
        <th>Status</th>
        <th>Document</th>
      </tr>
    </thead>
    <tbody>
      {% for c in certs %}
        <tr>
          <td>
            <strong>{% if c.certificate_type == 'Other' and c.custom_title %}{{ c.custom_title }}{% else %}{{ c.get_certificate_type_display }}{% endif %}</strong>
            {% if c.custom_title and c.certificate_type != 'Other' %}<br><small style="color:var(--muted);">{{ c.custom_title }}</small>{% endif %}
          </td>
          <td>{{ c.certificate_no }}</td>
          <td>{{ c.issuing_authority|default:"—" }}</td>
          <td>{{ c.issued_date|date:"Y-m-d"|default:"—" }}</td>
          <td><strong>{{ c.expiry_date|date:"Y-m-d" }}</strong></td>
          <td>
            {% if c.expiry_date < today %}
              <span class="tag badge-red">Expired</span>
            {% elif c.expiry_date <= soon_cutoff %}
              <span class="tag badge-amber">Expiring Soon</span>
            {% else %}
              <span class="tag badge-green">Valid</span>
            {% endif %}
          </td>
          <td>
            {% if c.document_file %}
              <a href="{{ c.document_file.url }}" target="_blank" class="link-btn">View File</a>
            {% else %}
              <span style="color:var(--muted);">No file</span>
            {% endif %}
          </td>
        </tr>
      {% empty %}
        <tr>
          <td colspan="7" style="text-align:center; padding:22px; color:var(--muted);">
            No additional certificates uploaded yet. Use the form above to add Driving Licence, Defensive Driving, or Medical certificates.
          </td>
        </tr>
      {% endfor %}
    </tbody>
  </table>
</div>
{% endblock %}

```

### `templates/fleet/form.html`
```html
{% extends 'base.html' %}
{% block header_title %}{{ title }}{% endblock %}
{% block content %}
<div class="heading">
  </div>

<form id="apexfleet-record-form" method="post" enctype="multipart/form-data" class="card form-card">
  {% csrf_token %}

  {% if form.non_field_errors %}
    <div class="alert-error">
      {% for err in form.non_field_errors %}{{ err }}<br>{% endfor %}
    </div>
  {% endif %}

  <div class="form-grid">
    {% for field in form %}
      <div class="form-group {% if field.field.widget.input_type == 'textarea' or field.name == 'description' %}span-2{% endif %}">
        <label for="{{ field.id_for_label }}">
          {{ field.label }}
          {% if field.field.required %}<span class="req">*</span>{% endif %}
        </label>
        {{ field }}
        {% if field.help_text %}
{% endif %}
        {% for error in field.errors %}
          <div class="field-error">{{ error }}</div>
        {% endfor %}
      </div>
    {% endfor %}
  </div>

  <div class="form-actions">
    <a href="javascript:history.back()" class="button secondary">Cancel</a>
  </div>
</form>
{% endblock %}

```

### `templates/fleet/inspection_form.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  
  </div>

<form id="apexfleet-inspection-form" method="post" class="card">
  {% csrf_token %}
  <div class="cards" style="grid-template-columns: repeat(auto-fit, minmax(210px, 1fr)); margin-top: 0;">
    <div>
      <label><strong>Inspection Type</strong>
        <select name="inspection_type" onchange="window.location.href='?type=' + this.value">
          <option value="PreTrip" {% if selected_type == 'PreTrip' %}selected{% endif %}>Pre-Trip</option>
          <option value="PreMobilisation" {% if selected_type == 'PreMobilisation' %}selected{% endif %}>Pre-Mobilisation</option>
          <option value="Technical" {% if selected_type == 'Technical' %}selected{% endif %}>Technical Checklist</option>
        </select>
      </label>
    </div>
    <div>
      <label><strong>Vehicle</strong>
        <select name="vehicle" required>
          <option value="">-- Select Vehicle --</option>
          {% for v in vehicles %}<option value="{{ v.pk }}">{{ v }}</option>{% endfor %}
        </select>
      </label>
    </div>
    <div>
      <label><strong>Driver / Inspector</strong>
        <select name="driver" required>
          <option value="">-- Select Driver --</option>
          {% for d in drivers %}<option value="{{ d.pk }}">{{ d }}</option>{% endfor %}
        </select>
      </label>
    </div>
    <div>
      <label><strong>Current Odometer (KM)</strong>
        <input type="number" step="0.1" min="0" name="odometer_km" placeholder="e.g. 89621.0">
      </label>
    </div>
  </div>

  <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px; margin: 18px 0 12px;">
    <h3 style="margin:0;">{{ template.name }} (v{{ template.version }})</h3>
    <button type="button" class="button secondary" id="addCustomCheckRowBtn">Add Custom Field</button>
  </div>

  <div class="tablewrap">
    <table id="checklistTable">
      <thead>
        <tr>
          <th style="width:45px">#</th>
          <th>Inspection Item</th>
          <th style="width:125px">Fail Severity</th>
          <th style="width:230px">Result</th>
          <th>Comment / Defect Note (Required if Fail)</th>
        </tr>
      </thead>
      <tbody id="checklistBody">
        {% for item in items %}
        <tr>
          <td>{{ item.display_order }}</td>
          <td><strong>{{ item.label }}</strong></td>
          <td><span class="tag">{{ item.severity_on_fail }}</span></td>
          <td>
            <div style="display:flex; gap:12px; align-items:center;">
              <label style="margin:0; font-weight:600; color:#15803d;"><input type="radio" name="res_{{ item.pk }}" value="Pass" checked style="width:auto; display:inline;"> Pass</label>
              <label style="margin:0; font-weight:600; color:#b91c1c;"><input type="radio" name="res_{{ item.pk }}" value="Fail" style="width:auto; display:inline;"> Fail</label>
              <label style="margin:0; font-weight:600; color:#475569;"><input type="radio" name="res_{{ item.pk }}" value="NA" style="width:auto; display:inline;"> N/A</label>
            </div>
          </td>
          <td>
            <input type="text" name="cmt_{{ item.pk }}" placeholder="Describe issue if failed..." style="margin-top:0;">
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <div style="margin-top:20px; display:flex; gap:10px;">
    <a href="{% url 'module_list' 'inspection' %}" class="button secondary">Cancel</a>
  </div>
</form>
{% endblock %}

```

### `templates/fleet/journey_form.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  
  </div>

<form id="apexfleet-journey-form" method="post" class="card form-card" style="max-width: 1050px;">
  {% csrf_token %}

  <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:8px;">1. Trip &amp; Route Details</h3>
  <div class="form-grid">
    <div class="form-group">
      <label>Vehicle <span class="req">*</span></label>
      <select name="vehicle" required>
        <option value="">-- Select Vehicle --</option>
        {% for v in vehicles %}
          <option value="{{ v.pk }}" {% if obj and obj.vehicle_id == v.pk %}selected{% endif %}>{{ v }} ({{ v.status }})</option>
        {% endfor %}
      </select>
    </div>

    <div class="form-group">
      <label>Assigned Driver <span class="req">*</span></label>
      <select name="driver" required>
        <option value="">-- Select Driver --</option>
        {% for d in drivers %}
          <option value="{{ d.pk }}" {% if obj and obj.driver_id == d.pk %}selected{% endif %}>{{ d }}</option>
        {% endfor %}
      </select>
    </div>

    <div class="form-group">
      <label>Departure Site / Origin <span class="req">*</span></label>
      <input type="text" name="origin" value="{{ obj.origin|default:'' }}" placeholder="e.g. Kampala Pool Fleet" required>
    </div>

    <div class="form-group">
      <label>Destination Site <span class="req">*</span></label>
      <input type="text" name="destination" value="{{ obj.destination|default:'' }}" placeholder="e.g. Tilenga Base Camp - Buliisa" required>
    </div>

    <div class="form-group">
      <label>Planned Departure <span class="req">*</span></label>
      <input type="datetime-local" name="planned_departure" value="{% if obj.planned_departure %}{{ obj.planned_departure|date:'Y-m-d\TH:i' }}{% endif %}" required>
    </div>

    <div class="form-group">
      <label>Estimated Arrival (ETA) <span class="req">*</span></label>
      <input type="datetime-local" name="estimated_arrival" value="{% if obj.estimated_arrival %}{{ obj.estimated_arrival|date:'Y-m-d\TH:i' }}{% endif %}" required>
    </div>

    <div class="form-group">
      <label>Trip Purpose <span class="req">*</span></label>
      <input type="text" name="purpose" value="{{ obj.purpose|default:'' }}" placeholder="e.g. Field equipment delivery / Staff rotation" required>
    </div>

    <div class="form-group">
      <label>Route Risk Rating</label>
      <select name="risk_level">
        <option value="Low" {% if obj.risk_level == 'Low' %}selected{% endif %}>Low Risk (Daylight, paved main road)</option>
        <option value="Medium" {% if obj.risk_level == 'Medium' %}selected{% endif %}>Medium Risk (Long distance / murram / heavy rain)</option>
        <option value="High" {% if obj.risk_level == 'High' %}selected{% endif %}>High Risk (Night driving / heavy load / remote)</option>
      </select>
    </div>

    <div class="form-group">
      <label>Number of Passengers</label>
      <input type="number" min="0" name="passenger_count" value="{{ obj.passenger_count|default:0 }}">
    </div>

    <div class="form-group">
      <label>Journey Status</label>
      <select name="status">
        <option value="Submitted" {% if obj.status == 'Submitted' %}selected{% endif %}>Pending Approval</option>
        <option value="Approved" {% if obj.status == 'Approved' %}selected{% endif %}>Approved / Cleared to Depart</option>
        <option value="InTransit" {% if obj.status == 'InTransit' %}selected{% endif %}>In Transit</option>
        <option value="Completed" {% if obj.status == 'Completed' %}selected{% endif %}>Completed / Arrived Safely</option>
        <option value="Rejected" {% if obj.status == 'Rejected' %}selected{% endif %}>Rejected / Safety Hold</option>
      </select>
    </div>

    <div class="form-group span-2">
      <label>Approved Waypoints / Rest Stops</label>
      <input type="text" name="waypoints" value="{{ obj.waypoints|default:'' }}" placeholder="e.g. Luweero -> Nakasongola -> Masindi -> Buliisa">
    </div>
  </div>

  <h3 style="margin-top:26px; border-bottom:1px solid var(--border); padding-bottom:8px;">2. Pre-Departure Driver Road Safety Questionnaire</h3>
  <p style="color: var(--muted); font-size: 13px; margin-top: 0;">All 8 road safety checks must be verified before departure. Any "No" answer automatically places the journey on safety hold.</p>

  <div class="tablewrap">
    <table>
      <thead>
        <tr>
          <th style="width:45px;">#</th>
          <th>Road Safety Question</th>
          <th style="width:190px;">Driver Response</th>
        </tr>
      </thead>
      <tbody>
        {% for q_name, q_label, q_val in safety_questions %}
        <tr>
          <td>{{ forloop.counter }}</td>
          <td><strong>{{ q_label }}</strong></td>
          <td>
            <div style="display:flex; gap:16px; align-items:center;">
              <label style="margin:0; color:#15803d; font-weight:700;">
                <input type="radio" name="{{ q_name }}" value="yes" {% if q_val %}checked{% endif %} style="width:auto; display:inline;"> Yes
              </label>
              <label style="margin:0; color:#b91c1c; font-weight:700;">
                <input type="radio" name="{{ q_name }}" value="no" {% if not q_val %}checked{% endif %} style="width:auto; display:inline;"> No
              </label>
            </div>
          </td>
        </tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <div class="form-group" style="margin-top: 16px;">
    <label>Driver / Supervisor Safety Remarks</label>
    <textarea name="driver_declaration_notes" rows="2" placeholder="Note any route hazards, weather warnings, or fatigue mitigation measures...">{{ obj.driver_declaration_notes|default:'' }}</textarea>
  </div>

  <div class="form-actions">
    <a href="{% url 'module_list' 'journey' %}" class="button secondary">Cancel</a>
  </div>
</form>
{% endblock %}

```

### `templates/fleet/list.html`
```html
{% extends 'base.html' %}{% block content %}<div class="heading"></div><div class="card tablewrap"><table><tr>{% if kind == 'vehicle' %}<th>Registration</th><th>Make / model</th><th>Location</th><th>Status</th>{% elif kind == 'driver' %}<th>Employee no.</th><th>Name</th><th>Licence expiry</th><th>Status</th>{% else %}<th>Number</th><th>Vehicle</th><th>Status</th><th>Cost</th>{% endif %}<th></th></tr>{% for x in rows %}<tr>{% if kind == 'vehicle' %}<td>{{x.registration_no|default:x.vin}}</td><td>{{x.make}} {{x.model}}</td><td>{{x.location}}</td><td>{{x.status}}</td>{% elif kind == 'driver' %}<td>{{x.employee_no}}</td><td>{{x.full_name}}</td><td>{{x.licence_expiry}}</td><td>{{x.status}}</td>{% else %}<td>{{x.work_order_no}}</td><td>{{x.vehicle}}</td><td>{{x.status}}</td><td>{{x.currency}} {{x.estimated_cost}}</td>{% endif %}<td>{% if kind != 'workorder' or x.editable %}<a href="{% url kind|add:'_edit' x.pk %}">Edit</a>{% else %}<span>Locked</span>{% endif %}</td></tr>{% empty %}<tr><td colspan="5">No records yet.</td></tr>{% endfor %}</table></div>{% endblock %}

```

### `templates/fleet/module_list.html`
```html
{% extends 'base.html' %}
{% load status_tags %}
{% block content %}
<div class="heading" style="display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:12px;margin-bottom:16px;">
  
  <div class="action-group" style="display:flex;gap:8px;align-items:center;">
    {% if not request.is_all_orgs and request.perms.can_import_export and kind in 'vehicle,driver,fuel,item,inspection' %}
      {% endif %}
    {% if not request.is_all_orgs %}
      {% endif %}
  </div>
</div>

<form method="get" id="realtimeFilterForm" class="card filter-bar" style="display:flex;gap:10px;align-items:center;flex-wrap:wrap;padding:12px 14px;margin-bottom:14px;">
  <input type="search" id="realtimeTableSearch" name="q" value="{{ q }}" placeholder="Type to search {{ title|lower }} in real time..." class="filter-search" style="flex:1 1 240px;height:36px;">

  {% if status_choices %}
    <select id="realtimeStatusFilter" name="status" class="filter-select" style="height:36px;min-width:165px;">
      <option value="">All Statuses</option>
      {% for val, label in status_choices %}
        <option value="{{ val }}" {% if status_val == val %}selected{% endif %}>{{ label }}</option>
      {% endfor %}
    </select>
  {% endif %}

  <select id="realtimeSortSelect" name="sort" class="filter-select" style="height:36px;min-width:175px;">
    <option value="-created_at" {% if sort_val == '-created_at' %}selected{% endif %}>Newest First</option>
    <option value="created_at" {% if sort_val == 'created_at' %}selected{% endif %}>Oldest First</option>
    <option value="-updated_at" {% if sort_val == '-updated_at' %}selected{% endif %}>Recently Updated</option>
    <option value="alpha_asc">Name (A → Z)</option>
    <option value="alpha_desc">Name (Z → A)</option>
  </select>

  <button type="button" id="realtimeResetBtn" class="button secondary" style="display:{% if q or status_val %}inline-flex{% else %}none{% endif %};">Reset</button>
</form>

<div class="card tablewrap">
  <table id="realtimeDataTable">
    <thead>
      <tr>
        <th>Record</th>
        <th>Status</th>
        <th>Created</th>
        <th>Updated</th>
        <th style="text-align:right;">Actions</th>
      </tr>
    </thead>
    <tbody id="realtimeTableBody">
      {% for x in rows %}
        <tr data-label="{{ x|lower }}"
            data-status="{{ x.status|default:''|lower }}"
            data-created="{{ x.created_at|date:'U' }}"
            data-updated="{{ x.updated_at|date:'U' }}">
          <td><a href="{% url 'module_detail' kind x.pk %}" class="row-link"><strong>{{ x }}</strong></a></td>
          <td>
            {% if x.status %}
              <span class="tag {{ x.status|status_badge }}">{{ x.status }}</span>
            {% else %}
              <span style="color:#64748b;">—</span>
            {% endif %}
          </td>
          <td>{{ x.created_at|date:'Y-m-d H:i' }}</td>
          <td>{{ x.updated_at|date:'Y-m-d H:i' }}</td>
          <td style="text-align:right;">
            {% if not request.is_all_orgs and x.editable|default_if_none:True %}
              <a href="{% url 'module_edit' kind x.pk %}" class="button secondary" style="height:30px;min-height:30px;padding:0 10px;font-size:12px;">Edit</a>
            {% elif not x.editable|default_if_none:True %}
              <span class="tag">Locked</span>
            {% else %}
              <a href="{% url 'module_detail' kind x.pk %}" class="button secondary" style="height:30px;min-height:30px;padding:0 10px;font-size:12px;">View</a>
            {% endif %}
          </td>
        </tr>
      {% empty %}
        <tr class="empty-db-row">
          <td colspan="5" style="text-align:center;padding:28px;color:#64748b;">No records found.</td>
        </tr>
      {% endfor %}
      <tr id="noFilterMatchRow" style="display:none;">
        <td colspan="5" style="text-align:center;padding:28px;color:#64748b;">No records match your search or filter.</td>
      </tr>
    </tbody>
  </table>
</div>
{% endblock %}

```

### `templates/fleet/reports.html`
```html
{% extends 'base.html' %}
{% load status_tags %}
{% block content %}
<div class="heading no-print">
  
  <div class="action-group">
    {% if request.perms.can_import_export %}<a class="button secondary " href="?type={{ report_type }}&status={{ status_filter }}&date_from={{ date_from }}&date_to={{ date_to }}&format=csv" aria-label="Download Csv">DOWNLOAD CSV</a>{% endif %}
    <button type="button" class="button " data-action="print" aria-label="Print / Save Pdf">PRINT / SAVE PDF</button>
  </div>
</div>

<!-- Interactive Report Builder Form -->
<form method="get" class="card filter-bar no-print">
    <select id="id_report_type" name="type" data-action="submit-on-change" class="filter-select" style="min-width: 260px; background:#fff; color:#0f172a;">
    {% for r_key, r_name in report_types %}
      <option value="{{ r_key }}" {% if report_type == r_key %}selected{% endif %}>{{ r_name }}</option>
    {% endfor %}
  </select>

  <input type="text" name="status" value="{{ status_filter }}" placeholder="Status filter (optional)..." style="width: 170px; margin-top: 0;">
  <input type="date" name="date_from" value="{{ date_from }}" title="From Date" style="width: 155px; margin-top: 0;">
  <input type="date" name="date_to" value="{{ date_to }}" title="To Date" style="width: 155px; margin-top: 0;">

  <button type="submit" class="button">Generate Report</button>
</form>

<!-- Save Report Preset & Saved Library -->
<div class="card no-print" style="margin-bottom: 18px; padding: 14px 18px;">
  <form method="post" style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
    {% csrf_token %}
    <input type="hidden" name="action" value="save_preset">
    <input type="hidden" name="type" value="{{ report_type }}">
    <input type="hidden" name="status" value="{{ status_filter }}">
    <input type="hidden" name="date_from" value="{{ date_from }}">
    <input type="hidden" name="date_to" value="{{ date_to }}">
    <strong style="font-size: 13px; color: #112846;">Save This Report:</strong>
    <input type="text" name="preset_title" placeholder="e.g. Weekly Tilenga Fuel Summary" required style="flex:1; min-width:220px; margin-top:0; padding:8px 10px;">
    <button type="submit" class="button secondary">Save Preset</button>
  </form>

  {% if saved_presets %}
    <div style="margin-top: 12px; padding-top: 10px; border-top: 1px solid var(--border); display: flex; gap: 8px; flex-wrap: wrap; align-items: center;">
{% for p in saved_presets %}
        <span class="tag" style="display:inline-flex; align-items:center; gap:6px; background:#f1f5f9;">
          <a href="?type={{ p.report_type }}&status={{ p.status_filter }}&date_from={{ p.date_from|date:'Y-m-d' }}&date_to={{ p.date_to|date:'Y-m-d' }}" style="text-decoration:none; color:#112846;">{{ p.title }}</a>
          <form method="post" style="display:inline; margin:0;">
            {% csrf_token %}
            <input type="hidden" name="action" value="delete_preset">
            <input type="hidden" name="preset_id" value="{{ p.pk }}">
            <button type="submit" aria-label="Delete preset" style="background:none !important; border:0 !important; box-shadow:none !important; color:#b91c1c !important; height:auto !important; min-height:0 !important; padding:0 4px !important; font-size:14px !important;">Delete</button>
          </form>
        </span>
      {% endfor %}
    </div>
  {% endif %}
</div>

<!-- Printable Executive Report Output -->
<div class="card print-sheet">
  <div class="doc-letterhead">
    <div class="doc-brand">
      <div class="doc-logo-row">
        <span class="doc-accent-bar"></span>
        <div>
          <div class="doc-app-name">ApexFleet</div>
          <div class="doc-org-name">{{ request.org.name|default:"Enterprise Fleet Operations" }}</div>
        </div>
      </div>
      <div class="doc-subtitle">OPERATIONAL ANALYTICS REPORT &bull; {{ report_label|upper }}</div>
    </div>

    <div class="doc-meta-box">
      <div class="doc-ref">{{ report_label }}</div>
      <div class="doc-timestamp">Generated: {% now "d M Y, H:i" %} EAT</div>
      <div class="doc-timestamp">Prepared By: {{ request.user.get_full_name|default:request.user.username }}</div>
    </div>
  </div>

  {% if summary %}
    <div class="cards" style="grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); margin-top: 0;">
      {% for s_label, s_val in summary %}
        <article style="background:#f8fafc;">
          <span>{{ s_label }}</span>
          <b>{{ s_val }}</b>
        </article>
      {% endfor %}
    </div>
  {% endif %}

  <div class="tablewrap">
    <table class="doc-table">
      <thead>
        <tr>
          {% for h in headers %}<th>{{ h }}</th>{% endfor %}
        </tr>
      </thead>
      <tbody>
        {% for row in rows %}
          <tr>
            {% for cell in row %}<td>{{ cell }}</td>{% endfor %}
          </tr>
        {% empty %}
          <tr><td colspan="{{ headers|length }}" style="text-align:center; padding:24px; color:var(--muted);">No records matched your report filters.</td></tr>
        {% endfor %}
      </tbody>
    </table>
  </div>

  <div class="doc-signatures">
    <div class="sig-box">
      <div class="sig-line" style="display:flex; align-items:flex-end; padding-bottom:4px; font-weight:700; color:#112846; font-size:13.5px;">
        {{ request.user.get_full_name|default:request.user.username }}
      </div>
      <strong>Prepared / Generated By</strong>
      <small>{{ request.user.get_full_name|default:request.user.username }} &bull; {% now "d M Y" %}</small>
    </div>
    <div class="sig-box">
      <div class="sig-line"></div>
      <strong>Reviewed By (Operations / Finance)</strong>
      <small>Name, Signature &amp; Date</small>
    </div>
    <div class="sig-box">
      <div class="sig-line"></div>
      <strong>Approved / Official Stamp</strong>
      <small>ApexFleet Control Center</small>
    </div>
  </div>
</div>
{% endblock %}

```

### `templates/fleet/vehicle_certificates.html`
```html
{% extends 'base.html' %}
{% block content %}
<div class="heading">
  
  <div class="action-group">
    <a class="button secondary " href="{% url 'module_detail' 'vehicle' vehicle.pk %}" aria-label="View Vehicle">VIEW VEHICLE</a>
    <a class="button" href="{% url 'module_list' 'vehicle' %}">Done &amp; Finish</a>
  </div>
</div>

<form method="post" enctype="multipart/form-data" class="card form-card" style="max-width: 1020px; margin-bottom: 20px;">
  {% csrf_token %}
  <h3 style="margin-top:0; border-bottom:1px solid var(--border); padding-bottom:8px;">Add Insurance, Roadworthiness, or Inspection Certificate</h3>
  <div class="form-grid">
    <div class="form-group">
      <label>Certificate Type <span class="req">*</span></label>
      <select name="certificate_type" required>
        {% for val, lbl in cert_types %}
          <option value="{{ val }}">{{ lbl }}</option>
        {% endfor %}
      </select>
    </div>

    <div class="form-group">
      <label>Policy / Certificate Number <span class="req">*</span></label>
      <input type="text" name="certificate_no" placeholder="e.g. UAP-COMP-2026-8841" required>
    </div>

    <div class="form-group">
      <label>Custom Title (if Other / Specific Permit)</label>
      <input type="text" name="custom_title" placeholder="e.g. UNRA Abnormal Load Permit">
    </div>

    <div class="form-group">
      <label>Issuing Authority / Insurer</label>
      <input type="text" name="issuing_authority" placeholder="e.g. UAP Old Mutual / URA / SGS Uganda">
    </div>

    <div class="form-group">
      <label>Issue Date</label>
      <input type="date" name="issued_date">
    </div>

    <div class="form-group">
      <label>Expiry Date <span class="req">*</span></label>
      <input type="date" name="expiry_date" required>
    </div>

    <div class="form-group">
      <label>Upload Scanned Certificate (PDF / JPG / PNG)</label>
      <input type="file" name="document_file" accept=".pdf,.jpg,.jpeg,.png">
    </div>

    <div class="form-group">
      <label>Remarks</label>
      <input type="text" name="notes" placeholder="e.g. Comprehensive cover including East Africa COMESA">
    </div>
  </div>

  <div class="form-actions">
    </div>
</form>

<div class="card tablewrap" style="max-width: 1020px;">
  <h3 style="margin-top:0;">Recorded Vehicle Certificates ({{ certs|length }})</h3>
  <table>
    <thead>
      <tr>
        <th>Certificate</th>
        <th>Policy / Ref No.</th>
        <th>Issuing Authority</th>
        <th>Issued</th>
        <th>Expiry Date</th>
        <th>Status</th>
        <th>Document</th>
      </tr>
    </thead>
    <tbody>
      {% for c in certs %}
        <tr>
          <td><strong>{% if c.certificate_type == 'Other' and c.custom_title %}{{ c.custom_title }}{% else %}{{ c.get_certificate_type_display }}{% endif %}</strong></td>
          <td>{{ c.certificate_no }}</td>
          <td>{{ c.issuing_authority|default:"—" }}</td>
          <td>{{ c.issued_date|date:"Y-m-d"|default:"—" }}</td>
          <td><strong>{{ c.expiry_date|date:"Y-m-d" }}</strong></td>
          <td>
            {% if c.expiry_date < today %}
              <span class="tag badge-red">Expired</span>
            {% elif c.expiry_date <= soon_cutoff %}
              <span class="tag badge-amber">Expiring Soon</span>
            {% else %}
              <span class="tag badge-green">Valid</span>
            {% endif %}
          </td>
          <td>
            {% if c.document_file %}
              <a href="{{ c.document_file.url }}" target="_blank" class="link-btn">View File</a>
            {% else %}
              <span style="color:var(--muted);">No file</span>
            {% endif %}
          </td>
        </tr>
      {% empty %}
        <tr>
          <td colspan="7" style="text-align:center; padding:22px; color:var(--muted);">
            No vehicle certificates recorded yet. Add Comprehensive Insurance, Third-Party, or Roadworthiness details above.
          </td>
        </tr>
      {% endfor %}
    </tbody>
  </table>
</div>
{% endblock %}

```

### `templates/registration/login.html`
```html
{% load static %}<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>Sign In | ApexFleet</title>
  <link rel="icon" type="image/svg+xml" href="{% static 'img/apexfleet-icon.svg' %}">
  <link rel="stylesheet" href="{% static 'css/app.css' %}?v=20261118.5">
</head>
<body class="login-shell suite-login-shell">
  <main class="suite-login-card" aria-labelledby="login-title">
    <div class="suite-login-brand">
      <span class="suite-login-mark">A</span>
      <span><strong>Apex</strong>Fleet</span>
    </div>
    <h1 id="login-title">ApexFleet Operations</h1>
    <form method="post" class="suite-login-form">
      {% csrf_token %}
      {% if form.errors or form.non_field_errors %}
        <div class="alert-error">
          {% for err in form.non_field_errors %}{{ err }}<br>{% endfor %}
          {% if not form.non_field_errors %}Invalid credentials or organization selection.{% endif %}
        </div>
      {% endif %}
      <label class="sr-only" for="id_username">Username</label>
      <input type="text" name="username" id="id_username" autofocus autocomplete="username" placeholder="Username" required>
      <label class="sr-only" for="id_password">Password</label>
      <input type="password" name="password" id="id_password" autocomplete="current-password" placeholder="Password" required>
      <label class="sr-only" for="id_organization">Organization</label>
      <select name="organization" id="id_organization" required>
        <option value="">Select organization</option>
        <option value="all" {% if request.POST.organization == "all" %}selected{% endif %}>All Organizations (Superusers only)</option>
        {% for org in organizations %}
          <option value="{{ org.pk }}" {% if request.POST.organization == org.pk|stringformat:"s" %}selected{% endif %}>{{ org.name }}</option>
        {% endfor %}
      </select>
      <p class="suite-login-help">Superusers may select All Organizations. Other users must select an assigned organization.</p>
      <button type="submit" class="suite-login-button">Login</button>
    </form>
  </main>
</body>
</html>

```
