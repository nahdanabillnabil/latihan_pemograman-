# server.py
import socket

host = '0.0.0.0'  # mendengarkan semua IP
port = 5000

server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server_socket.bind((host, port))
server_socket.listen(1)

print(f"[SERVER] Menunggu koneksi di {host}:{port}...")
conn, addr = server_socket.accept()
print(f"[SERVER] Terhubung dengan {addr}")

while True:
    data = conn.recv(1024).decode()
    if not data:
        break
    print(f"Client: {data}")
    pesan = input("Server: ")
    conn.send(pesan.encode())

conn.close()
server_socket.close()