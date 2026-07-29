from domain.user import User
from domain.encryption import EncryptionManager
from domain.passwordpolicy import PasswordPolicy

class UserManager:
    def __init__(self, userrepo):
        self.ur = userrepo

    def login(self, username, password):
        try:
            userDTO = self.ur.getByUsername(username)
            user = User(userDTO.id, userDTO.username, userDTO.password)
            assert user.verifyPassword(password)
        except Exception:
            raise ValueError("Incorrect username or password")
        return EncryptionManager.generate_key_from_password(password)

    def register(self, username, password):
        PasswordPolicy.validate(password)
        try:
            hashed_pw = EncryptionManager.hash_master_password(password)
            self.ur.save(username, hashed_pw)
        except Exception:
            raise ValueError("Registration failed")

    def deleteUser(self, user):
        try:
            self.ur.deleteUser(user)
            return True
        except Exception:
            raise ValueError(f"Failed to delete user {user}")