import socket

# Create TCP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

HOST = "127.0.0.1"
PORT = 5000

# Connect to DNS server
client_socket.connect((HOST, PORT))

# Get domain name from user
domain = input("Enter domain name: ")

# Send domain name to server
client_socket.send(domain.encode())

# Receive IP address
ip_address = client_socket.recv(1024).decode()

# Display result
print("IP Address:", ip_address)

# Close connection
client_socket.close()