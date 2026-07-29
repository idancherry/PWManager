import pytest
from cryptography.fernet import InvalidToken

from domain.encryption import EncryptionManager


def test_generate_key_from_password_is_deterministic():
    key1 = EncryptionManager.generate_key_from_password("hunter2")
    key2 = EncryptionManager.generate_key_from_password("hunter2")
    assert key1 == key2


def test_generate_key_from_password_differs_per_password():
    key1 = EncryptionManager.generate_key_from_password("hunter2")
    key2 = EncryptionManager.generate_key_from_password("different")
    assert key1 != key2


def test_encrypt_decrypt_roundtrip():
    key = EncryptionManager.generate_key_from_password("hunter2")
    ciphertext = EncryptionManager.encrypt_password("supersecret", key)
    assert ciphertext != "supersecret"
    assert EncryptionManager.decrypt_password(ciphertext, key) == "supersecret"


def test_decrypt_with_wrong_key_fails():
    key = EncryptionManager.generate_key_from_password("hunter2")
    wrong_key = EncryptionManager.generate_key_from_password("wrongpw")
    ciphertext = EncryptionManager.encrypt_password("supersecret", key)
    with pytest.raises(InvalidToken):
        EncryptionManager.decrypt_password(ciphertext, wrong_key)


def test_hash_master_password_uses_random_salt():
    hash1 = EncryptionManager.hash_master_password("hunter2")
    hash2 = EncryptionManager.hash_master_password("hunter2")
    assert hash1 != hash2
    assert EncryptionManager.verify_master_password("hunter2", hash1)
    assert EncryptionManager.verify_master_password("hunter2", hash2)


def test_verify_master_password_rejects_wrong_password():
    stored = EncryptionManager.hash_master_password("hunter2")
    assert not EncryptionManager.verify_master_password("wrongpw", stored)


def test_hash_master_password_not_plaintext():
    stored = EncryptionManager.hash_master_password("hunter2")
    assert "hunter2" not in stored
