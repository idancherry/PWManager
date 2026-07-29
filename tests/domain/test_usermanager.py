import sqlite3
from unittest.mock import MagicMock

import pytest

from dal.userDTO import UserDTO
from domain.encryption import EncryptionManager
from domain.usermanager import UserManager


def make_manager_with_user(username, password):
    stored_hash = EncryptionManager.hash_master_password(password)
    repo = MagicMock()
    repo.getByUsername.return_value = UserDTO(1, username, stored_hash)
    return UserManager(repo), repo


def test_login_success_returns_encryption_key():
    manager, repo = make_manager_with_user("alice", "Hunter2!Secure")
    key = manager.login("alice", "Hunter2!Secure")
    assert key == EncryptionManager.generate_key_from_password("Hunter2!Secure")


def test_login_wrong_password_raises():
    manager, repo = make_manager_with_user("alice", "Hunter2!Secure")
    with pytest.raises(ValueError):
        manager.login("alice", "wrongpw")


def test_login_unknown_user_raises():
    repo = MagicMock()
    repo.getByUsername.return_value = None
    manager = UserManager(repo)
    with pytest.raises(ValueError):
        manager.login("nobody", "Hunter2!Secure")


def test_register_stores_hashed_password_not_plaintext():
    repo = MagicMock()
    manager = UserManager(repo)
    manager.register("alice", "Hunter2!Secure")
    saved_username, saved_password = repo.save.call_args[0]
    assert saved_username == "alice"
    assert saved_password != "Hunter2!Secure"
    assert EncryptionManager.verify_master_password("Hunter2!Secure", saved_password)


def test_register_wraps_repo_errors():
    repo = MagicMock()
    repo.save.side_effect = sqlite3.IntegrityError()
    manager = UserManager(repo)
    with pytest.raises(ValueError):
        manager.register("alice", "Hunter2!Secure")


def test_register_rejects_weak_password():
    repo = MagicMock()
    manager = UserManager(repo)
    with pytest.raises(ValueError):
        manager.register("alice", "weak")
    repo.save.assert_not_called()


def test_delete_user_success():
    repo = MagicMock()
    manager = UserManager(repo)
    assert manager.deleteUser("alice") is True
    repo.deleteUser.assert_called_once_with("alice")


def test_delete_user_repo_failure_raises():
    repo = MagicMock()
    repo.deleteUser.side_effect = Exception("boom")
    manager = UserManager(repo)
    with pytest.raises(ValueError):
        manager.deleteUser("alice")
