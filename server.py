import socket
import threading
import os
from dotenv import load_dotenv

# load environment variables
load_dotenv()

HOST = os.getenv("HOST", "0.0.0.0")
PORT = int(os.getenv("PORT", "5555"))

clients = {}
lock = threading.Lock()

def broadcast(message, sender=None):
    with lock:
        recipients = list(clients.items())

    for client, username in recipients:
        if client != sender:
            try:
                client.sendall(message.encode("utf-8"))
            except OSError:
                remove_client(client)

def remove_client(client):
    with lock:
        username = clients.pop(client, None)

    if username:
        print(f"{username} disconnected.")
        broadcast(f"[SERVER] {username} left the chat")

    try:
        client.close()
    except OSError:
        pass


def handle_client(client, address):
    username = None

    try:
        client.sendall(b"Enter your username: ")

        username_data = b""

        while not username_data.endswith(b"\n"):
            chunk = client.recv(1024)

            if not chunk:
                return

            username_data += chunk

            if len(username_data) > 1024:
                return

        username = username_data.decode("utf-8").strip()

        if not username:
            return

        if not username:
            return

        with lock:
            clients[client] = username

        print(f"{username} connected from {address}")

        broadcast(f"[SERVER] {username} joined the chat.\n")

        client.sendall(b"[SERVER] Welcome to the TCP chat!\n")

        buffer = ""

        while True:
            data = client.recv(4096)

            if not data:
                break

            buffer += data.decode("utf-8", errors="replace")

            while "\n" in buffer:
                message, buffer = buffer.split("\n", 1)

                if message.strip().lower() == "/quit":
                    return

                if message.strip():
                    formatted = f"{username}: {message}\n"
                    print(formatted, end="")
                    broadcast(formatted, client)
    except (ConnectionError, OSError) as error:
        print(f"Connection error: {error}")

    finally:
        remove_client(client)


def start_server():
    server = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    server.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server.bind((HOST, PORT))
    server.listen()

    print(f"TCP Chat Server running on {HOST}:{PORT}")

    try:
        while True:
            client, address = server.accept()

            print(f"New connection from {address}")

            thread = threading.Thread(
                target=handle_client,
                args=(client, address),
                daemon=True
            )

            thread.start()

    except KeyboardInterrupt:
        print("\nShutting down server.")

    finally:
        server.close()


if __name__ == "__main__":
    start_server()
