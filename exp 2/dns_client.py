import socket

HOST = "127.0.0.1"
PORT = 5000

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
    try:
        client_socket.connect((HOST, PORT))
        domain = input("Enter domain name: ").strip()
        client_socket.sendall(domain.encode())
        response = client_socket.recv(4096).decode()
        print("\nDNS Resolution Result:")
        print(response)
    except ConnectionRefusedError:
        print("Error: DNS server is not running.")
    except OSError as error:
        print("Network error:", error)
