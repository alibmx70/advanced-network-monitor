from django.db import models

class Device(models.Model):
    name = models.CharField(max_length=100, unique=True)
    ip_address = models.GenericIPAddressField()
    snmp_community = models.CharField(max_length=50, default='public') # SNMP v2c community string
    
    def __str__(self):
        return self.name

class InterfaceData(models.Model):
    device = models.ForeignKey(Device, on_delete=models.CASCADE, related_name='interface_data')
    interface_name = models.CharField(max_length=100)
    in_octets = models.BigIntegerField() # Traffic in
    out_octets = models.BigIntegerField() # Traffic out
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp']