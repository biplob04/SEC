import socket
import threading

HOST = '127.0.0.1'
PORT = 50007

clients = []

def handle_client(conn, addr):
    with conn:
        print('Connected by', addr)
        while True:
            try:
                data = conn.recv(1024)
                if not data:
                    break
                print(f'[{addr}] {data}')
                broadcast(data, conn)
            except:
                break
    print(f'Connection closed by {addr}')
    conn.close()
    clients.remove(conn)

def broadcast(message, sender_conn):
    for client in clients:
        if client != sender_conn:
            try:
                client.send(message)
            except:
                pass

def server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((HOST, PORT))
        s.listen(1)

        client_num = 0
        while True:
            conn, addr = s.accept()
            conn.send(f'{client_num}'.encode("utf-8"))
            client_num += 1
            clients.append(conn)
            threading.Thread(target=handle_client, args=(conn, addr)).start()
            print(f'Active connections: {len(clients)}')

if __name__ == "__main__":
    server()