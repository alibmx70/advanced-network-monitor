from django.urls import path
from .views import DeviceStatusView, InterfaceTrafficView

urlpatterns = [
    path('status/', DeviceStatusView.as_view(), name='device-status'),
    path('traffic/<int:device_id>/', InterfaceTrafficView.as_view(), name='interface-traffic'),
]