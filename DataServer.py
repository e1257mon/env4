
import socket
from datetime import datetime

try:
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    server.bind(("127.0.0.1", 6013))
    server.listen(1)

    print("Server is waiting...")

    while True:
        client, address = server.accept()

        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        client.sendall((date + "\n").encode())

        client.close()

except Exception as e:
    print("Server error:", e)
