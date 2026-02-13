import socket
from Crypto.Cipher import AES
import base64

key = b'1234567890123456'  # Same key

def encrypt_message(message):
    cipher = AES.new(key, AES.MODE_ECB)
    padded_message = message + (16 - len(message) % 16) * " "
    encrypted = cipher.encrypt(padded_message.encode())
    return base64.b64encode(encrypted)

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12345))

message = input("Enter message: ")
encrypted_message = encrypt_message(message)

client.send(encrypted_message)
print("Encrypted message sent!")

client.close()
