from ipaddress import ip_network

# Дан адрес узла, поэтому разрешим ненулевые биты узла.
net = ip_network("95.106.135.150/255.255.255.0", strict=False)
print(sum(map(int, str(net.network_address).split("."))))
