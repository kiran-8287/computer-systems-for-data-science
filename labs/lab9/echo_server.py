import socket

HOST = '127.0.0.1'
PORT = 5000
BUFFER_SIZE = 1024


def handle_client(client_socket, addr):
    print(f"[CONNECTED] {addr}")

    try:
        while True:
            data = client_socket.recv(BUFFER_SIZE)

            # TODO: Detect client disconnect
            if not data:
                print(f"[DISCONNECTED] {addr}")
                break
            
            message = data.decode()
            # TODO: Echo data back using correct send method
            if message.lower() == "exit":
                print(f"[EXIT]{addr}")
            
            client_socket.sendall(data)
            

    except Exception as e:
        print(f"[ERROR] {addr}: {e}")

    finally:
        # TODO: Close client socket
        client_socket.close()


def main():
    # TODO: Create TCP socket (IPv4, STREAM)
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    

    # TODO: Enable SO_REUSEADDR
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

    # TODO: Bind to (HOST, PORT)
    server_socket.bind((HOST,PORT))

    # TODO: Listen with backlog = 5
    server_socket.listen(5)
    print(f"[STARTED] Echo Server on {HOST}:{PORT}")

    try:
        while True:
            client_socket, addr = server_socket.accept()
            handle_client(client_socket, addr)

    except KeyboardInterrupt:
        print("\n[SHUTDOWN] Server stopping")

    finally:
        # TODO: Close server socket
        server_socket.close()


if __name__ == "__main__":
    main()