import ipaddress


print(ipaddress.ip_network("234.95.131.37/255.255.192.0", strict=False).network_address)