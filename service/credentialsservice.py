class CredentialsService:
    def __init__(self, credmanager):
        self.credmanager = credmanager

    def setEncryptionKey(self, encryption_key):
        self.credmanager.setEncryptionKey(encryption_key)

    def domainObjectToRaw(self, cred):
        return ([cred.website, cred.username, cred.password])

    def convertObjects(self, creds):
        raw_creds = [self.domainObjectToRaw(cred) for cred in creds]
        return raw_creds

    def addCredentials(self, user, website, username, password):
        cred = self.credmanager.addCred(user, website, username, password)
        return cred

    def viewCredentials(self, user):
        creds = self.credmanager.viewCred(user)
        return creds

    def getCredByWebsite(self, user, website):
        cred = self.credmanager.getCredByWebsite(user, website)
        return None if cred is None else self.domainObjectToRaw(cred)

    def getWebsites(self, user):
        cred = self.credmanager.getWebsites(user)
        return cred

    def deleteCredentials(self, user, website):
        cred = self.credmanager.deleteCred(user, website)
        return cred

    def editCredentialsWebsite(self, user, oldwebsite, newwebsite):
        cred = self.credmanager.editCredentialsWebsite(user, oldwebsite, newwebsite)
        return cred

    def editCredentialsUsername(self, user, website, username):
        cred = self.credmanager.editCredentialsUsername(user, website, username)
        return cred

    def editCredentialsPassword(self, user, website, password):
        cred = self.credmanager.editCredentialsPassword(user, website, password)
        return cred