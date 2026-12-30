import socket

# Must match the server's address and port
HOST = "127.0.0.1"
PORT = 5000

if  __name__ == "__main__":
    # Create a TCP socket and close it automatically when done
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client:
        # Connect to the server; this fails if the server is not running
        client.connect((HOST, PORT))
        while True:
            # Read a line from the keyboard
            text = input("You (type quit to exit):")
            # Leave the loop when the user wants to stop
            if text == "quit":
                break
            # Skip empty input: sending nothing would make recv() wait forever
            if text == "":
                continue
            # Sockets send bytes, so convert the string with encode()
            client.sendall(text.encode("utf-8"))
            # Wait for the server's reply (up to 1024 bytes)
            reply = client.recv(1024)
            # Convert bytes back to a string with decode() and show it
            print("Server says:", reply.decode("utf-8"))
            