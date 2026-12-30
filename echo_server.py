import socket

# 127.0.0.1 means "this computer only"
HOST = "127.0.0.1"
# Port is like a door number; pick one above 1024 to avoid reserved ones
PORT = 5000



def run_server():
    # Create a TCP socket; "with" closes it automatically when we are done
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        # Allow restarting the server right away without "address in use"
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR,1)
        # Claim this address and port for our server
        server.bind((HOST, PORT))
        # Start waiting for incoming connections
        server.listen()
        print(f"Serve listening on {HOST}:{PORT}")
        # accept() blocks (waits) until a client connects
        # conn is a new socket just for this client;addr is its address
        conn, addr = server.accept()
        # Make sure the client connection is closed at the end too
        with conn:
            print(f"Connected by {addr}")
            while True:
                # Receive up to 1024 bytes from the client
                data = conn.recv(1024)
                # Empty bytes means the client closed the connection
                if not data:
                    break
                # Send exactly what we received back to the client
                conn.sendall(data)
            print("Client disconnected")


if __name__ == "__main__":
    run_server()