from django.contrib import admin
from .models import Device, InterfaceData

# Register your models here.
admin.site.register(Device)
admin.site.register(InterfaceData)