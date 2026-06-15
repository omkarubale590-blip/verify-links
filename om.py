import socket
from datetime import datetime

target = input("Enter IP Address or Website: ")

# Common Ports
ports = [21, 22, 23, 25, 53, 80, 110, 443]

print("\nScanning Started...")
print("Target:", target)
print("Time:", datetime.now())

open_ports = []

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)

    result = s.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")
        open_ports.append(port)

    s.close()

print("\n----- Vulnerability Report -----")

if open_ports:
    print("Open Ports Found:")
    for port in open_ports:
        print("-", port)

    if 23 in open_ports:
        print("Warning: Telnet (Port 23) is insecure.")

    if 21 in open_ports:
        print("Warning: FTP (Port 21) may use weak authentication.")

else:
    print("No common open ports found.")

print("\nScan Completed.")