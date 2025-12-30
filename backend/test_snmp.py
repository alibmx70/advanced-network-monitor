# test_snmp.py
from pysnmp.hlapi import *

print("Sending SNMP request to 8.8.8.8...")

try:
    error_indication, error_status, error_index, var_binds = next(
        getCmd(SnmpEngine(),
               CommunityData('public'),
               UdpTransportTarget(('8.8.8.8', 161), timeout=5, retries=1),
               ContextData(),
               ObjectType(ObjectIdentity('SNMPv2-MIB', 'sysDescr', 0))
        )
    )

    if error_indication:
        print(f"ERROR: {error_indication}")
    elif error_status:
        print(f"ERROR: {error_status.prettyPrint()} at {error_index and var_binds[int(error_index)-1][0] or '?'}")
    else:
        for varBind in var_binds:
            print(f"SUCCESS: {varBind[0].prettyPrint()} = {varBind[1].prettyPrint()}")

except Exception as e:
    print(f"CRITICAL ERROR: {e}")

print("Test finished.")