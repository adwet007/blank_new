import base64
from Crypto.Cipher import AES
from Crypto.Protocol.KDF import PBKDF2
import os, sys
from loguru import logger

try:
    key = b"key1"
    iv = b"ivtestywertqwert"  
    salt = b"salt"
    if not (key and iv and salt):
        raise Exception("error while fetching details for key/iv/salt")
except Exception as e:
    logger.error(f"error occurred. details: {e}")
    sys.exit(0)

BS = 16
pad = lambda s: s + (BS - len(s) % BS) * chr(BS - len(s) % BS)
unpad = lambda s: s[:-ord(s[-1])]

def get_private_key():
    
    return PBKDF2(key, salt, dkLen=32, count=1000)

def encrypt(raw):
    raw = pad(raw).encode("utf-8")
    cipher = AES.new(get_private_key(), AES.MODE_CBC, iv)
    return base64.b64encode(cipher.encrypt(raw))

def decrypt(enc):
    cipher = AES.new(get_private_key(), AES.MODE_CBC, iv)
    decrypted = cipher.decrypt(base64.b64decode(enc)).decode("utf-8")
    return unpad(decrypted)


# message = "12345678"
# encrypted = encrypt(message)
# print("Encrypted:", encrypted)

# decrypted = decrypt(encrypted)
# print("Decrypted:", decrypted)

