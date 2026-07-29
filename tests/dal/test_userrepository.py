import sqlite3

import pytest

from dal.userrepository import UserRepository


@pytest.fixture
def repo(db_connection):
    return UserRepository(db_connection)


def test_save_and_get_by_username(repo):
    user_id = repo.save("alice", "hashedpw")
    assert user_id is not None
    user = repo.getByUsername("alice")
    assert user.username == "alice"
    assert user.password == "hashedpw"


def test_get_by_username_not_found(repo):
    assert repo.getByUsername("nobody") is None


def test_exists(repo):
    assert repo.exists("alice") is False
    repo.save("alice", "hashedpw")
    assert repo.exists("alice") is True


def test_duplicate_username_raises(repo):
    repo.save("alice", "hashedpw")
    with pytest.raises(sqlite3.IntegrityError):
        repo.save("alice", "otherhash")


def test_delete_user(repo):
    repo.save("alice", "hashedpw")
    assert repo.deleteUser("alice") is True
    assert repo.getByUsername("alice") is None


def test_delete_user_not_found(repo):
    assert repo.deleteUser("nobody") is False
