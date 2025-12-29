from rest_framework import serializers
from .models import Device, InterfaceData

class DeviceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Device
        fields = ('id', 'name', 'ip_address', 'snmp_community')

class InterfaceDataSerializer(serializers.ModelSerializer):
    class Meta:
        model = InterfaceData
        fields = ('interface_name', 'in_octets', 'out_octets', 'timestamp')