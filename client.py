
import socket
import threading
import os
from dotenv import load_dotenv

load_dotenv()

HOST = os.getenv("SERVER_HOST", "127.0.0.1")
PORT = int(os.getenv("PORT", "5555"))


def receive_messages(client, running):
    try:
        while running.is_set():
            data = client.recv(4096)

            if not data:
                print("\nDisconnected from server.")
                running.clear()
                break

            print(data.decode("utf-8"), end="", flush=True)

    except OSError:
        if running.is_set():
            print("\nConnection closed unexpectedly.")

        running.clear()


def start_client():
    client = socket.socket(
        socket.AF_INET,
        socket.SOCK_STREAM
    )

    running = threading.Event()
    running.set()

    try:
        client.connect((HOST, PORT))

        print(f"Connected to {HOST}:{PORT}")

        prompt = client.recv(1024).decode("utf-8")
        username = input(prompt).strip()

        if not username:
            print("Username cannot be empty.")
            return

        client.sendall((username + "\n").encode("utf-8"))

        receiver = threading.Thread(
            target=receive_messages,
            args=(client, running),
            daemon=True
        )

        receiver.start()

        print("\nType messages to chat.")
        print("Type /quit to exit.\n")

        while running.is_set():
            try:
                message = input()

                if not running.is_set():
                    break

                client.sendall(
                    (message + "\n").encode("utf-8")
                )

                if message.strip().lower() == "/quit":
                    break

            except (ConnectionError, OSError):
                print("\nUnable to send message.")
                break

    except ConnectionRefusedError:
        print("Could not connect. Is the server running?")

    except (ConnectionError, OSError) as error:
        print(f"Network error: {error}")

    finally:
        running.clear()

        try:
            client.shutdown(socket.SHUT_RDWR)
        except OSError:
            pass

        client.close()
        print("Client disconnected.")


if __name__ == "__main__":
    start_client()
