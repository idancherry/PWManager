from cryptography.fernet import Fernet
import base64
import hashlib
import hmac
import os

PBKDF2_ITERATIONS = 200_000

class EncryptionManager:

    @staticmethod
    def generate_key_from_password(master_password):
        hashed = hashlib.sha256(master_password.encode()).digest()
        key = base64.urlsafe_b64encode(hashed)
        return key

    @staticmethod
    def encrypt_password(plaintext_password, key):
        cipher = Fernet(key)
        encrypted = cipher.encrypt(plaintext_password.encode())
        return encrypted.decode()

    @staticmethod
    def decrypt_password(encrypted_password, key):
        cipher = Fernet(key)
        decrypted = cipher.decrypt(encrypted_password.encode())
        return decrypted.decode()

    @staticmethod
    def hash_master_password(password, salt=None):
        salt = salt or os.urandom(16)
        digest = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ITERATIONS)
        return f"{salt.hex()}${digest.hex()}"

    @staticmethod
    def verify_master_password(password, stored_hash):
        salt_hex, _, digest_hex = stored_hash.partition("$")
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
        actual = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, PBKDF2_ITERATIONS)
        return hmac.compare_digest(actual, expected)