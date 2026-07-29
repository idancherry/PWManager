from domain.encryption import EncryptionManager
from domain.user import User


def make_user(password):
    stored_hash = EncryptionManager.hash_master_password(password)
    return User(1, "alice", stored_hash)


def test_verify_password_correct():
    user = make_user("hunter2")
    assert user.verifyPassword("hunter2") is True


def test_verify_password_incorrect():
    user = make_user("hunter2")
    assert user.verifyPassword("wrongpw") is False
