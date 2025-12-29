from rest_framework.views import APIView
from rest_framework.response import Response
from pysnmp.hlapi import *
from .models import Device, InterfaceData
from datetime import datetime, timedelta
import time

class DeviceStatusView(APIView):
    """
    API endpoint to get the latest status for all monitored devices.
    """
    def get(self, request):
        devices = Device.objects.all()
        results = []
        for device in devices:
            # Example: Get system description (OID: 1.3.6.1.2.1.1.1.0)
            try:
                error_indication, error_status, error_index, var_binds = next(
                    getCmd(SnmpEngine(),
                           CommunityData(device.snmp_community),
                           UdpTransportTarget((device.ip_address, 161), timeout=2, retries=1),
                           ContextData(),
                           ObjectType(ObjectIdentity('SNMPv2-MIB', 'sysDescr', 0))
                )
                if error_indication:
                    status = 'Error'
                    detail = str(error_indication)
                elif error_status:
                    status = 'Error'
                    detail = f"{error_status.prettyPrint()} at {error_index and var_binds[int(error_index)-1][0] or '?'}"
                else:
                    description = var_binds[0][1].prettyPrint()
                    status = 'Online'
                    detail = description[:80] + '...' # Show first 80 chars
            except Exception as e:
                status = 'Offline'
                detail = 'Connection failed or timeout'

            results.append({
                'id': device.id,
                'name': device.name,
                'ip': device.ip_address,
                'status': status,
                'detail': detail
            })
        return Response(results)

class InterfaceTrafficView(APIView):
    """
    API endpoint to get traffic data for a specific device's interfaces.
    """
    def get(self, request, device_id):
        device = Device.objects.get(id=device_id)
        # This is a simplified example for interface 1
        # OID for ifInOctets and ifOutOctets for interface 1
        in_octets_oid = '1.3.6.1.2.1.2.2.1.10.1'
        out_octets_oid = '1.3.6.1.2.1.2.2.1.16.1'

        try:
            # Get Inbound Traffic
            error_indication, error_status, error_index, var_binds = next(
                getCmd(SnmpEngine(),
                       CommunityData(device.snmp_community),
                       UdpTransportTarget((device.ip_address, 161)),
                       ContextData(),
                       ObjectType(ObjectIdentity(in_octets_oid))
            )
            in_val = int(var_binds[0][1])

            # Get Outbound Traffic
            error_indication, error_status, error_index, var_binds = next(
                getCmd(SnmpEngine(),
                       CommunityData(device.snmp_community),
                       UdpTransportTarget((device.ip_address, 161)),
                       ContextData(),
                       ObjectType(ObjectIdentity(out_octets_oid))
            )
            out_val = int(var_binds[0][1])

            # Save the latest data point
            InterfaceData.objects.create(
                device=device,
                interface_name='eth0', # Example interface name
                in_octets=in_val,
                out_octets=out_val
            )

            # Get data for the last hour for the chart
            one_hour_ago = datetime.now() - timedelta(hours=1)
            data_points = InterfaceData.objects.filter(
                device=device, timestamp__gte=one_hour_ago
            ).order_by('timestamp')

            chart_data = [
                {'time': dp.timestamp.strftime('%H:%M:%S'), 'in': dp.in_octets, 'out': dp.out_octets}
                for dp in data_points
            ]
            return Response(chart_data)

        except Exception as e:
            return Response({'error': str(e)}, status=500)