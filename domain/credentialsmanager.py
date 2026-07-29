from domain.credentials import Credentials
import sqlite3
from domain.encryption import EncryptionManager

class CredentialsManager:
    def __init__(self, credrepo, encryption_key=None):
        self.repo = credrepo
        self.encryption_key = encryption_key

    def setEncryptionKey(self, encryption_key):
        self.encryption_key = encryption_key

    def dtoToObject(self, dto):
        if dto is None: return None
        return Credentials(
            dto.id,
            dto.userid,
            dto.website,
            dto.username,
            EncryptionManager.decrypt_password(
                    dto.password,
                    self.encryption_key
        ))

    def convertDtos(self, dtos):
        if dtos is None: return None
        creds = [self.dtoToObject(cred) for cred in dtos]
        return creds

    def addCred(self, user, website, username, password):
        try:
            encrypted_pw = EncryptionManager.encrypt_password(
                password,
                self.encryption_key
            )
            self.repo.addCred(user, website, username, encrypted_pw)
        except sqlite3.IntegrityError:
            raise ValueError(f"A credential for {website} already exists")

    def getWebsites(self, user):
        websites = self.repo.getWebsites(user)
        return websites or None

    def getCredByWebsite(self, user, website):
        cred = self.dtoToObject(self.repo.getCredByWebsite(user, website))
        return cred

    def viewCred(self, user):
        creds = self.convertDtos(self.repo.getCredByUser(user))
        return creds

    def deleteCred(self, user, website):
        res = self.repo.deleteCred(user, website)
        if not res:
            raise ValueError(f"Failed to delete credential for {website}")
        return res

    def editCredentialsWebsite(self, user, oldwebsite, newwebsite):
        try:
            self.repo.editCredentialsWebsite(user, oldwebsite, newwebsite)
        except sqlite3.IntegrityError:
            raise ValueError(f"A credential for {newwebsite} already exists")

    def editCredentialsUsername(self, user, website, username):
        res = self.repo.editCredentialsUsername(user, website, username)
        if not res:
            raise ValueError(f"No credential found for {website}")
        return res

    def editCredentialsPassword(self, user, website, password):
        encrypted_pw = EncryptionManager.encrypt_password(
            password,
            self.encryption_key
        )
        res = self.repo.editCredentialsPassword(user, website, encrypted_pw)
        if not res:
            raise ValueError(f"No credential found for {website}")
        return res