import socket

def run_client():
    # We changed these two lines to point to your local server!
    target_host = '127.0.0.1'
    target_port = 8080

    # Create a socket object
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client_socket.connect((target_host, target_port))

    # Construct the raw HTTP request
    http_request = f"GET / HTTP/1.1\r\nHost: {target_host}\r\nConnection: close\r\n\r\n"
    
    print(f"--- Sending Raw HTTP Request ---\n{http_request}")
    client_socket.sendall(http_request.encode())

    # Receive and print the response
    response = b""
    while True:
        data = client_socket.recv(4096)
        if not data:
            break
        response += data
        
    print("--- Received Raw HTTP Response ---")
    print(response.decode())
    client_socket.close()

if __name__ == '__main__':
    run_client()