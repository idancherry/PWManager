import sqlite3
from unittest.mock import MagicMock

import pytest

from dal.credentialsDTO import CredentialsDTO
from domain.credentialsmanager import CredentialsManager
from domain.encryption import EncryptionManager

KEY = EncryptionManager.generate_key_from_password("hunter2")


def make_manager():
    repo = MagicMock()
    return CredentialsManager(repo, KEY), repo


def test_add_cred_encrypts_password_before_storing():
    manager, repo = make_manager()
    manager.addCred("alice", "github.com", "alice123", "supersecret")
    args = repo.addCred.call_args[0]
    assert args[:3] == ("alice", "github.com", "alice123")
    stored_password = args[3]
    assert stored_password != "supersecret"
    assert EncryptionManager.decrypt_password(stored_password, KEY) == "supersecret"


def test_add_cred_duplicate_raises_value_error():
    manager, repo = make_manager()
    repo.addCred.side_effect = sqlite3.IntegrityError()
    with pytest.raises(ValueError):
        manager.addCred("alice", "github.com", "alice123", "supersecret")


def test_dto_to_object_decrypts_password():
    manager, repo = make_manager()
    encrypted = EncryptionManager.encrypt_password("supersecret", KEY)
    dto = CredentialsDTO(1, 2, "github.com", "alice123", encrypted)
    cred = manager.dtoToObject(dto)
    assert cred.website == "github.com"
    assert cred.username == "alice123"
    assert cred.password == "supersecret"


def test_dto_to_object_none_returns_none():
    manager, repo = make_manager()
    assert manager.dtoToObject(None) is None


def test_convert_dtos_none_returns_none():
    manager, repo = make_manager()
    assert manager.convertDtos(None) is None


def test_convert_dtos_list():
    manager, repo = make_manager()
    encrypted = EncryptionManager.encrypt_password("supersecret", KEY)
    dtos = [CredentialsDTO(1, 2, "github.com", "alice123", encrypted)]
    creds = manager.convertDtos(dtos)
    assert len(creds) == 1
    assert creds[0].password == "supersecret"


def test_get_websites_returns_none_when_empty():
    manager, repo = make_manager()
    repo.getWebsites.return_value = []
    assert manager.getWebsites("alice") is None


def test_get_websites_returns_list():
    manager, repo = make_manager()
    repo.getWebsites.return_value = [("github.com",)]
    assert manager.getWebsites("alice") == [("github.com",)]


def test_get_cred_by_website():
    manager, repo = make_manager()
    encrypted = EncryptionManager.encrypt_password("supersecret", KEY)
    repo.getCredByWebsite.return_value = CredentialsDTO(1, 2, "github.com", "alice123", encrypted)
    cred = manager.getCredByWebsite("alice", "github.com")
    assert cred.password == "supersecret"


def test_view_cred():
    manager, repo = make_manager()
    encrypted = EncryptionManager.encrypt_password("supersecret", KEY)
    repo.getCredByUser.return_value = [CredentialsDTO(1, 2, "github.com", "alice123", encrypted)]
    creds = manager.viewCred("alice")
    assert creds[0].password == "supersecret"


def test_delete_cred_success():
    manager, repo = make_manager()
    repo.deleteCred.return_value = True
    assert manager.deleteCred("alice", "github.com") is True


def test_delete_cred_failure_raises():
    manager, repo = make_manager()
    repo.deleteCred.return_value = False
    with pytest.raises(ValueError):
        manager.deleteCred("alice", "github.com")


def test_edit_website_duplicate_raises():
    manager, repo = make_manager()
    repo.editCredentialsWebsite.side_effect = sqlite3.IntegrityError()
    with pytest.raises(ValueError):
        manager.editCredentialsWebsite("alice", "old.com", "new.com")


def test_edit_username_not_found_raises():
    manager, repo = make_manager()
    repo.editCredentialsUsername.return_value = False
    with pytest.raises(ValueError):
        manager.editCredentialsUsername("alice", "github.com", "newname")


def test_edit_username_success():
    manager, repo = make_manager()
    repo.editCredentialsUsername.return_value = True
    assert manager.editCredentialsUsername("alice", "github.com", "newname") is True


def test_edit_password_encrypts_and_stores():
    manager, repo = make_manager()
    repo.editCredentialsPassword.return_value = True
    manager.editCredentialsPassword("alice", "github.com", "newsecret")
    stored_password = repo.editCredentialsPassword.call_args[0][2]
    assert EncryptionManager.decrypt_password(stored_password, KEY) == "newsecret"


def test_edit_password_not_found_raises():
    manager, repo = make_manager()
    repo.editCredentialsPassword.return_value = False
    with pytest.raises(ValueError):
        manager.editCredentialsPassword("alice", "github.com", "newsecret")


def test_set_encryption_key_changes_key_used():
    manager, repo = make_manager()
    new_key = EncryptionManager.generate_key_from_password("other")
    manager.setEncryptionKey(new_key)
    manager.addCred("alice", "github.com", "alice123", "supersecret")
    stored_password = repo.addCred.call_args[0][3]
    assert EncryptionManager.decrypt_password(stored_password, new_key) == "supersecret"
