from domain.encryption import EncryptionManager

class User:
    def __init__(self, id, username, password):
        self.id = id
        self.username = username
        self.password = password

    def verifyPassword(self, pw):
        return EncryptionManager.verify_master_password(pw, self.password)