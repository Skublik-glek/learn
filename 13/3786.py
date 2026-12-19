import ipaddress

mask = ipaddress.ip_address("255.255.240.0")
print(f"{mask:b}")
ip = ipaddress.ip_address("232.126.150.18")
print(f"{ip:b}")
pc = int("011000010010",2)
print(pc)