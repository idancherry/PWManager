from unittest.mock import MagicMock

from domain.credentials import Credentials
from service.credentialsservice import CredentialsService


def test_set_encryption_key_delegates():
    cm = MagicMock()
    service = CredentialsService(cm)
    service.setEncryptionKey(b"key")
    cm.setEncryptionKey.assert_called_once_with(b"key")


def test_domain_object_to_raw():
    cm = MagicMock()
    service = CredentialsService(cm)
    cred = Credentials(1, 2, "github.com", "alice123", "supersecret")
    assert service.domainObjectToRaw(cred) == ["github.com", "alice123", "supersecret"]


def test_convert_objects():
    cm = MagicMock()
    service = CredentialsService(cm)
    creds = [Credentials(1, 2, "github.com", "alice123", "supersecret")]
    assert service.convertObjects(creds) == [["github.com", "alice123", "supersecret"]]


def test_add_credentials_delegates():
    cm = MagicMock()
    service = CredentialsService(cm)
    service.addCredentials("alice", "github.com", "alice123", "supersecret")
    cm.addCred.assert_called_once_with("alice", "github.com", "alice123", "supersecret")


def test_get_cred_by_website_none():
    cm = MagicMock()
    cm.getCredByWebsite.return_value = None
    service = CredentialsService(cm)
    assert service.getCredByWebsite("alice", "github.com") is None


def test_get_cred_by_website_found():
    cm = MagicMock()
    cm.getCredByWebsite.return_value = Credentials(1, 2, "github.com", "alice123", "supersecret")
    service = CredentialsService(cm)
    assert service.getCredByWebsite("alice", "github.com") == ["github.com", "alice123", "supersecret"]
