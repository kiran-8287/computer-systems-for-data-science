import socket

HOST = '127.0.0.1'
PORT = 7000
BUFFER_SIZE = 1024

def main():
    # TODO: Create TCP socket
    sock = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    # TODO: Connect to server
    sock.connect((HOST,PORT))
    

    while True:
        user_input = input("Enter features (comma-separated) or 'exit': ")

        if user_input.lower() == 'exit':
            break

        # TODO: Send input to server
        sock.sendall(user_input.encode())

        # TODO: Receive prediction
        response = sock.recv(BUFFER_SIZE)

        # TODO: Decode and print response
        if not response:
            print("Server disconnected")
            break
        
        print("Prediction: ",response.decode())

    # TODO: Close socket
    sock.close()


if __name__ == "__main__":
    main()