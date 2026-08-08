import socket

target = input("Enter target IP: ")

ports = [21, 22, 23, 25, 53, 80, 443, 8080]

print("\nCyberShield Network Security Scanner")
print("------------------------------------")

for port in ports:
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)

    result = sock.connect_ex((target, port))

    if result == 0:
        print("Port", port, "is OPEN")
    else:
        print("Port", port, "is CLOSED")

    sock.close()
