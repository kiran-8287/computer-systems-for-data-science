import socket

HOST = '127.0.0.1'
PORT = 7000
BUFFER_SIZE = 1024

# Simple "model" (replace with real ML later)
def predict(features):
    # TODO: Convert features into floats
    features = [float(x) for x in features]

    # TODO: Implement a simple rule-based model
    # Example:
    if sum(features) > 10:
        return "Class A"
    else:
        return "Class B"

def main():
    # TODO: Create TCP socket
    server_socket = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

    # TODO: Bind and listen
    server_socket.bind((HOST,PORT))
    server_socket.listen(5)
    print(f"ML Server running on {HOST}:{PORT}")

    while True:
        # TODO: Accept connection
        client_socket, addr = server_socket.accept()
        print(f"Connected: {addr}")

        while True:
            # TODO: Receive data
            data = client_socket.recv(BUFFER_SIZE)

            # TODO: Handle client disconnect
            if not data:
                print(f"DISCONNECTED: {addr}")
                break

            # TODO: Decode incoming data
            raw_input = data.decode()

            # TODO: Parse input into feature list
            features = raw_input.split(",")

            # TODO: Call predict()
            result = predict(features)

            # TODO: Send prediction back to client
            client_socket.sendall(result.encode())

        # TODO: Close client socket
        client_socket.close()


if __name__ == "__main__":
    main()