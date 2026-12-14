ips = ["10.0.0.1", "192.168.1.5", "10.0.0.7"]
new_ips = [ip for ip in ips if ip.startswith("10.")]
ip = [new_ips.split(".") for new_ips in new_ips]
last_int = [int(ip[-1]) for ip in ip]
print(last_int)