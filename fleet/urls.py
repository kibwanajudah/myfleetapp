from django.urls import path
from . import views
from .tenancy import switch_organization
from .driver_certs import driver_certificates
from .vehicle_certs import vehicle_certificates

urlpatterns = [
    path("batch-upload/<str:kind>/", views.batch_upload, name="batch_upload"),
    path("batch-upload/<str:kind>/sample/", views.batch_sample_csv, name="batch_sample_csv"),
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
    path("module/<str:kind>/bulk-delete/", views.module_bulk_delete, name="module_bulk_delete"),
    path("module/<str:kind>/new/", views.edit, name="module_new"),
    path("module/<str:kind>/<str:pk>/", views.module_detail, name="module_detail"),
    path("module/<str:kind>/<str:pk>/status/", views.advance_status, name="advance_status"),
    path("module/<str:kind>/<str:pk>/edit/", views.edit, name="module_edit"),
    path("module/<str:kind>/<str:pk>/delete/", views.module_delete, name="module_delete"),
    path("reports/", views.reports, name="reports"),
    path("export/<str:kind>/", views.export_csv, name="export_csv"),
]
