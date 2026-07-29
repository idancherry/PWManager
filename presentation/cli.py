import getpass
from presentation.credentialscli import CredentialsCLI

class CLI:
    def __init__(self, userService, credsservice):
        self.us = userService
        self.cs = credsservice
        self.credscli = CredentialsCLI(credsservice)

    def login(self):
        print("\n=== Login ===")
        username = input("Username: ")
        password = getpass.getpass("Password: ", echo_char="*")
        try:
            key = self.us.login(username, password)
            self.cs.setEncryptionKey(key)
            print("\n✅ Logged in successfully as " + username+"\n")
            return self.credscli.showMenu(username)
        except ValueError as e:
            print(f"❌ {e}")

    def register(self):
        print("\n=== Register ===")
        username = input("Username: ")

        i=3
        while(i>0):
            password = getpass.getpass("Password: " , echo_char="*" )
            renterpw = getpass.getpass("Reenter password: " , echo_char="*")
            if password != renterpw:
                print("❌ Passwords mismatch\n")
                i-=1
                continue
            try:
                self.us.register(username, password)
                i=0
                print("\n✅ User "+ username + " registered successfully\n")
                key = self.us.login(username, password)
                self.cs.setEncryptionKey(key)
                return self.credscli.showMenu(username)
            except Exception as e:
                print(f"❌ {e}")
                i-=1

    def deleteUser(self, user):
        try:
            self.us.deleteUser(user)
            print("✅ User "+user+" deleted successfully")
            return True
        except Exception as e:
            print(f"❌ {e}")
            return False

    def showMenu(self):
        while True:
            print("\n=== Password Manager ===")
            print("1. Login\n2. Register\n3. Exit")
            inp = self.credscli.checkNumInput(3)
            if inp==-1: continue
            res = None
            match inp:
                case 1: res = self.login()
                case 2: res = self.register()
                case 3:
                    print("\nGoodbye!")
                    break
            if res is not None:
                self.deleteUser(res)