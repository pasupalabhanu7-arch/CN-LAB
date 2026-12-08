import socket

# Create TCP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

# Bind server address
server_socket.bind((HOST, PORT))

# Listen for connections
server_socket.listen(5)

print("DNS Server is running...")
print("Waiting for client connection...")

while True:
    client_socket, address = server_socket.accept()

    print("Connected to:", address)

    domain = client_socket.recv(1024).decode()

    print("Received domain:", domain)

    try:
        ip_address = socket.gethostbyname(domain)
    except socket.gaierror:
        ip_address = "Domain name not found"

    client_socket.send(ip_address.encode())

    print("IP Address:", ip_address)

    client_socket.close()
