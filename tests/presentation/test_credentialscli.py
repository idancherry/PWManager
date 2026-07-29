from unittest.mock import MagicMock

from presentation.credentialscli import CredentialsCLI


def make_cli():
    return CredentialsCLI(MagicMock())


def test_check_num_input_valid(monkeypatch):
    cli = make_cli()
    monkeypatch.setattr("builtins.input", lambda _: "2")
    assert cli.checkNumInput(3) == 2


def test_check_num_input_out_of_range(monkeypatch):
    cli = make_cli()
    monkeypatch.setattr("builtins.input", lambda _: "5")
    assert cli.checkNumInput(3) == -1


def test_check_num_input_non_numeric(monkeypatch):
    cli = make_cli()
    monkeypatch.setattr("builtins.input", lambda _: "abc")
    assert cli.checkNumInput(3) == -1


def test_delete_user_confirm_yes(monkeypatch):
    cli = make_cli()
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert cli.deleteUser("alice") == "alice"


def test_delete_user_confirm_no(monkeypatch):
    cli = make_cli()
    monkeypatch.setattr("builtins.input", lambda _: "n")
    assert cli.deleteUser("alice") is None
