import socket
import threading

LOCAL_PORT = 6001
TARGET_IP = '127.0.0.1'
TARGET_PORT = 6000
BUFFER_SIZE = 1024


def receive_messages(sock):
    while True:
        # TODO: Receive message and sender address
        data, addr = sock.recvfrom(BUFFER_SIZE)

        # TODO: Decode message
        message = data.decode()

        print(f"\n[RECEIVED] {addr}: {message}")


def send_messages(sock):
    while True:
        msg = input()

        if msg.lower() == 'exit':
            break

        # TODO: Encode message
        data = msg.encode()

        # TODO: Send using sendto()
        sock.sendto(data,(TARGET_IP,TARGET_PORT))


def main():
    # TODO: Create UDP socket
    sock = socket.socket(socket.AF_INET,socket.SOCK_DGRAM)

    # TODO: Bind to LOCAL_PORT
    sock.bind(('0.0.0.0',LOCAL_PORT))
    print(f"[STARTED] UDP Chat on port {LOCAL_PORT}")

    # TODO: Start receiver thread (daemon=True)
    recv_thread = threading.Thread(target=receive_messages,args=(sock,),daemon=True)
    recv_thread.start()

    send_messages(sock)

    # TODO: Close socket
    sock.close()


if __name__ == "__main__":
    main()