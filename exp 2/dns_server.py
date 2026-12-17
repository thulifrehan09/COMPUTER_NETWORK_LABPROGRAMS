import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    print("DNS Server is running...")
    print("Waiting for client connection...")
    while True:
        client_socket, address = server_socket.accept()
        print("Connected to:", address)
        with client_socket:
            try:
                domain = client_socket.recv(1024).decode().strip()
                print("Received domain:", domain)
                ip_addresses = socket.gethostbyname_ex(domain)[2]
                response = ("IP Address(es): " + ", ".join(ip_addresses)
                            if ip_addresses else "No IP address found.")
            except socket.gaierror:
                response = "Error: Domain name could not be resolved."
            except UnicodeDecodeError:
                response = "Error: Invalid query received."
            client_socket.sendall(response.encode())
            print("Response sent:", response)
