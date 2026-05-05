import socket

def run_server():
    # Create a TCP/IP socket
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    # Bind the socket to the port
    server_socket.bind(('127.0.0.1', 8080))
    server_socket.listen(1)
    print("Server listening on http://127.0.0.1:8080")

    while True:
        # Wait for a connection
        client_connection, client_address = server_socket.accept()
        
        # Read the raw request from the client
        request = client_connection.recv(1024).decode()
        print(f"\n--- Received Raw HTTP Request ---\n{request}")

        # Construct the raw HTTP response
        # Rule: Status Line -> Headers -> Blank Line -> Body
        http_response = (
            "HTTP/1.1 200 OK\r\n"
            "Content-Type: text/html\r\n"
            "Connection: close\r\n"
            "\r\n"
            "<html><body><h1>Hello from Raw HTTP Server!</h1></body></html>"
        )
        
        # Send the response back to the client
        client_connection.sendall(http_response.encode())
        client_connection.close()

if __name__ == '__main__':
    run_server()