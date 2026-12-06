
import socket

try:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    # Connect to server on the same computer
    client.connect(("127.0.0.1", 6013))

    # Receive server's message
    date = client.recv(1024).decode().strip()

    print("Server date:", date)

    client.close()

except Exception as e:
    print("Client error:", e)
