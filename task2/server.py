import socket
from Crypto.Cipher import AES
import base64

key = b'1234567890123456'  # 16-byte key

def decrypt_message(encrypted_message):
    cipher = AES.new(key, AES.MODE_ECB)
    decrypted = cipher.decrypt(base64.b64decode(encrypted_message))
    return decrypted.strip().decode()

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 12345))
server.listen(1)

print("Server waiting for connection...")
conn, addr = server.accept()
print("Connected by", addr)

encrypted_data = conn.recv(1024)
print("Encrypted message:", encrypted_data.decode())

decrypted_message = decrypt_message(encrypted_data.decode())
print("Decrypted message:", decrypted_message)

conn.close()
