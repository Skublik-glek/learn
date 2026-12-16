import ipaddress


mask = ipaddress.ip_address("255.255.192.0")
print(f"{mask:b}")
ip = ipaddress.ip_address("234.95.131.37")
print(f"{ip:b}")
ip = ipaddress.IPv4Address(int('11101010010111111000000000000000', 2))
print(ip)