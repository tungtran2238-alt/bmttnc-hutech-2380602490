import os
import rsa

KEYS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keys")
PUBLIC_KEY_FILE = os.path.join(KEYS_DIR, "publicKey.pem")
PRIVATE_KEY_FILE = os.path.join(KEYS_DIR, "privateKey.pem")

class RSACipher:
    def __init__(self):
        os.makedirs(KEYS_DIR, exist_ok=True)

    def generate_keys(self):
        (public_key, private_key) = rsa.newkeys(1024)
        with open(PUBLIC_KEY_FILE, "wb") as f:
            f.write(public_key.save_pkcs1("PEM"))
        with open(PRIVATE_KEY_FILE, "wb") as f:
            f.write(private_key.save_pkcs1("PEM"))

    def load_keys(self):
        with open(PRIVATE_KEY_FILE, "rb") as f:
            private_key = rsa.PrivateKey.load_pkcs1(f.read())
        with open(PUBLIC_KEY_FILE, "rb") as f:
            public_key = rsa.PublicKey.load_pkcs1(f.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode("utf-8"), key)

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode("utf-8")
        except Exception:
            return False

    def sign(self, message, key):
        return rsa.sign(message.encode("utf-8"), key, "SHA-256")

    def verify(self, message, signature, key):
        try:
            return rsa.verify(message.encode("utf-8"), signature, key) == "SHA-256"
        except Exception:
            return False