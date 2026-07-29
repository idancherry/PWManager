class UserService:
    def __init__(self, usermanager):
        self.um = usermanager

    def login(self, username, password):
        loggedin = self.um.login(username, password)
        return loggedin

    def register(self, username, password):
        register = self.um.register(username, password)
        return register

    def deleteUser(self, username):
        return self.um.deleteUser(username)

