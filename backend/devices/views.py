# backend/devices/views.py
import subprocess
import re
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Device, InterfaceData
from datetime import datetime, timedelta
import random

class DeviceStatusView(APIView):
    """
    API endpoint to get latest status for all monitored devices using Ping.
    Provides more detailed information like hostname and response time.
    """
    def get(self, request):
        devices = Device.objects.all()
        results = []
        for device in devices:
            detail = 'Offline'
            status = 'Offline'
            response_time_ms = None
            hostname = None

            try:
                # -a برای تلاش برای پیدا کردن نام میزبان (hostname)
                # -n 1 برای ارسال فقط یک پاکت
                # -w 2000 برای تایم‌اوت ۲ ثانیه‌ای
                command = ['ping', '-a', '-n', '1', '-w', '2000', device.ip_address]
                result = subprocess.run(command, capture_output=True, text=True, timeout=5, encoding='cp437') # encoding برای ویندوز
                
                if result.returncode == 0:
                    status = 'Online'
                    # استخراج زمان پاسخ (مثلا: "time=12ms")
                    time_match = re.search(r'time[=<](\d+)ms', result.stdout)
                    if time_match:
                        response_time_ms = int(time_match.group(1))
                    
                    # استخراج نام میزبان (مثلا: "Pinging MyPC [192.168.1.10]")
                    hostname_match = re.search(r'Pinging\s+([^\s]+)', result.stdout)
                    if hostname_match:
                        hostname = hostname_match.group(1)
                    
                    detail = f'Online - {response_time_ms}ms'

            except FileNotFoundError:
                detail = 'Ping command not found'
            except Exception as e:
                detail = f'Error: {str(e)}'

            results.append({
                'id': device.id,
                'name': device.name,
                'ip': device.ip_address,
                'status': status,
                'detail': detail,
                'response_time_ms': response_time_ms,
                'hostname': hostname
            })
        return Response(results)

# این کلاس را بدون تغییر نگه می‌داریم
class InterfaceTrafficView(APIView):
    """
    API endpoint to get FAKE traffic data for a device's interface.
    """
    def get(self, request, device_id):
        device = Device.objects.get(id=device_id)
        chart_data = []
        for i in range(10):
            time_str = (datetime.now() - timedelta(minutes=i*6)).strftime('%H:%M:%S')
            chart_data.append({
                'time': time_str, 
                'in': random.randint(1000000, 5000000), 
                'out': random.randint(800000, 4000000)
            })
        return Response(reversed(chart_data))