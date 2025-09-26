import socket
import threading
import cryp_funcs

HOST = '127.0.0.1'
PORT = 50007

def receive_messages(sock):
    while True:
        try:
            print("Receiving message...")
            data = sock.recv(1024)
            decrypted_data = cryp_funcs.decrypt_data(b'sixteen byte key', data)
            if not data:
                break
            print("\n" + decrypted_data.decode("utf-8"))
        except:
            break

def client():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print("Connected to server")
        client_num = s.recv(1024).decode("utf-8")

        thread = threading.Thread(target=receive_messages, args=(s,))
        thread.daemon = True
        thread.start()

        while True:
            msg = input(f"Client {client_num}: ")
            msg = f'Client {client_num}: {msg}'
            encrypted_msg = cryp_funcs.encrypt_data(b'sixteen byte key', msg.encode('utf-8'))

            s.send(encrypted_msg)

if __name__ == "__main__":
    client()
