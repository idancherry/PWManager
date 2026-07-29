from unittest.mock import MagicMock

from service.userservice import UserService


def test_login_delegates_and_returns_key():
    um = MagicMock()
    um.login.return_value = b"key"
    service = UserService(um)
    assert service.login("alice", "hunter2") == b"key"
    um.login.assert_called_once_with("alice", "hunter2")


def test_register_delegates():
    um = MagicMock()
    service = UserService(um)
    service.register("alice", "hunter2")
    um.register.assert_called_once_with("alice", "hunter2")


def test_delete_user_delegates():
    um = MagicMock()
    um.deleteUser.return_value = True
    service = UserService(um)
    assert service.deleteUser("alice") is True
    um.deleteUser.assert_called_once_with("alice")
