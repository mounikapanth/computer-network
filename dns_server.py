import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5322

server.bind((host, port))
server.listen(5)

print("DNS Server is running...")
print("Waiting for client...")

conn, addr = server.accept()

print("Client connected!")

domain = conn.recv(1024).decode()
print("Received domain:", domain)

try:
    ip = socket.gethostbyname(domain)
except:
    ip = "Invalid domain"

conn.send(ip.encode())

print("IP address sent:", ip)

conn.close()
server.close()
