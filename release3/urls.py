from django.urls import path
from . import views
urlpatterns=[
 path("",views.dashboard,name="release3_dashboard"),
 path("records/<str:kind>/",views.records,name="release3_records"),
 path("records/<str:kind>/new/",views.record_edit,name="release3_new"),
 path("records/<str:kind>/<str:pk>/edit/",views.record_edit,name="release3_edit"),
 path("purchase-requests/<uuid:pk>/approve/",views.approve_request,name="release3_approve_request"),
]
