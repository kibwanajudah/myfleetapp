from django.urls import path
from . import views
urlpatterns=[path("",views.dashboard,name="release4_dashboard"),path("records/<str:kind>/",views.records,name="release4_records"),path("records/<str:kind>/new/",views.edit,name="release4_new"),path("records/<str:kind>/<str:pk>/edit/",views.edit,name="release4_edit"),path("invoices/<uuid:pk>/approve/",views.approve_invoice,name="release4_approve_invoice")]
