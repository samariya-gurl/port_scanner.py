import socket
from datetime import datetime

# Banner
print("-" * 50)
print("Simple Port Scanner")
print("-" * 50)

# Get target IP
target = input("Enter target IP address (e.g., 127.0.0.1): ")

# Validate IP format
try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("\nHostname could not be resolved.")
    exit()

# Print scanning information
print("-" * 50)
print(f"Scanning target: {target_ip}")
print(f"Time started: {datetime.now()}")
print("-" * 50)

# Port range to scan (common ports)
# You can modify this range
start_port = 1
end_port = 1024

open_ports = []

try:
    # Scan ports
    for port in range(start_port, end_port + 1):
        # Create a socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        socket.setdefaulttimeout(1)  # 1 second timeout
        
        # Try to connect
        result = sock.connect_ex((target_ip, port))
        
        if result == 0:
            print(f"Port {port}: OPEN")
            open_ports.append(port)
        
        sock.close()

except KeyboardInterrupt:
    print("\n\nScan interrupted by user.")
    exit()

except socket.error:
    print("\nCouldn't connect to server.")
    exit()

# Summary
print("-" * 50)
print(f"Scan completed at: {datetime.now()}")
print(f"Total open ports found: {len(open_ports)}")
if open_ports:
    print(f"Open ports: {open_ports}")
print("-" * 50)