from django.urls import path
from . import views

urlpatterns = [
    # getall device
    path('devices/', views.device_list),
    path('devices/<int:id>/', views.devices),
]