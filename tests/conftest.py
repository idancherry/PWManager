import pytest

from dal.database import DatabaseManager


@pytest.fixture
def db_connection():
    manager = DatabaseManager(":memory:")
    connection = manager.connect()
    yield connection
    manager.close()
