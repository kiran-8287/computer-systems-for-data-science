
import socket

HOST = '127.0.0.1'
PORT = 5000
BUFFER_SIZE = 1024


def main():
    # TODO: Create TCP socket
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        # TODO: Connect to server
        sock.connect((HOST,PORT))
        print(f"[CONNECTED] to {HOST}:{PORT}")

        while True:
            msg = input("Enter message (or 'exit'): ")
            
            if msg.lower() == 'exit':
                break

            # TODO: Encode message
            data = msg.encode()

            # TODO: Send using reliable method
            sock.sendall(data)

            # TODO: Receive response
            response = sock.recv(BUFFER_SIZE)
            print("Echo:", response.decode())

            # TODO: Handle server disconnect
            if not response:
                print("[SERVER CLOSED CONNECTION]")
                break            

    except Exception as e:
        print(f"[ERROR] {e}")

    finally:
        # TODO: Close socket
        sock.close()
        print("[DISCONNECTED]")


if __name__ == "__main__":
    main()