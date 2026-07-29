import sqlite3

import pytest

from dal.credentialsrepository import CredentialsRepository
from dal.userrepository import UserRepository


@pytest.fixture
def repos(db_connection):
    return UserRepository(db_connection), CredentialsRepository(db_connection)


def test_add_and_get_websites(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    assert credrepo.getWebsites("alice") == [("github.com",)]


def test_get_cred_by_website(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    cred = credrepo.getCredByWebsite("alice", "github.com")
    assert cred.website == "github.com"
    assert cred.username == "alice123"
    assert cred.password == "encpw"


def test_get_cred_by_website_not_found(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    assert credrepo.getCredByWebsite("alice", "missing.com") is None


def test_get_cred_by_user(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw1")
    credrepo.addCred("alice", "gmail.com", "alice@gmail.com", "encpw2")
    creds = credrepo.getCredByUser("alice")
    assert len(creds) == 2


def test_duplicate_website_for_user_raises(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    with pytest.raises(sqlite3.IntegrityError):
        credrepo.addCred("alice", "github.com", "otheruser", "encpw2")


def test_delete_cred(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    assert credrepo.deleteCred("alice", "github.com") is True
    assert credrepo.getWebsites("alice") == []


def test_delete_cred_not_found(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    assert credrepo.deleteCred("alice", "missing.com") is False


def test_edit_website(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    assert credrepo.editCredentialsWebsite("alice", "github.com", "gitlab.com") is True
    assert credrepo.getWebsites("alice") == [("gitlab.com",)]


def test_edit_username(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    assert credrepo.editCredentialsUsername("alice", "github.com", "newname") is True
    cred = credrepo.getCredByWebsite("alice", "github.com")
    assert cred.username == "newname"


def test_edit_password(repos):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    assert credrepo.editCredentialsPassword("alice", "github.com", "newencpw") is True
    cred = credrepo.getCredByWebsite("alice", "github.com")
    assert cred.password == "newencpw"


def test_deleting_user_cascades_to_credentials(repos, db_connection):
    userrepo, credrepo = repos
    userrepo.save("alice", "hashedpw")
    credrepo.addCred("alice", "github.com", "alice123", "encpw")
    userrepo.deleteUser("alice")
    cursor = db_connection.cursor()
    cursor.execute("SELECT * FROM credentials")
    assert cursor.fetchall() == []
