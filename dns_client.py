import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = "127.0.0.1"
port = 5322

client.connect((host, port))

domain = input("Enter domain name: ")

client.send(domain.encode())

ip = client.recv(1024).decode()

print("IP Address:", ip)

client.close()
