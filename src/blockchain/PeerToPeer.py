import socket
import threading

class Peer:
    def __init__(self, host, port):
        self.host = host
        self.port = port
        self.name = ""
        self.peer_id = None
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    def start(self):
        self.socket.bind((self.host, self.port))
        self.socket.listen()

        print(f"Listening for connections on {self.host}:{self.port}")
        while True:
            client_socket, client_address = self.socket.accept()
            print(f"Accepted connection from {client_address}")
            threading.Thread(target=self.handle_client, args=(client_socket,)).start()

    def handle_client(self, client_socket):
        try:
            client_socket.send("Welcome to the P2P network!".encode())
            name = client_socket.recv(1024).decode()
            self.name = name
            self.peer_id = hash(name)  # Generating a simple ID

            print(f"{self.name} ({self.peer_id}) is now connected.")
            while True:
                message = client_socket.recv(1024).decode()
                if not message:
                    break
                print(f"{self.name} ({self.peer_id}) received: {message}")
        except Exception as e:
            print("Error:", e)
        finally:
            print(f"{self.name} ({self.peer_id}) disconnected.")
            client_socket.close()

# Create peer instances
peer1 = Peer("127.0.0.1", 5000)
peer2 = Peer("127.0.0.1", 5001)

# Start the peers
threading.Thread(target=peer1.start).start()
threading.Thread(target=peer2.start).start()

# Simulate sending messages between peers
def simulate_messages():
    while True:
        try:
            message = input("Enter a message to send: ")
            if message.lower() == "exit":
                break
            peer1_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            peer1_socket.connect((peer1.host, peer1.port))
            peer1_socket.send(message.encode())
            peer1_socket.close()
        except Exception as e:
            print("Error:", e)

threading.Thread(target=simulate_messages).start()
