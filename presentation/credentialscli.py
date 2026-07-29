import getpass

class CredentialsCLI:
    def __init__(self, cs):
        self.cs = cs

    def checkNumInput(self, count):
        try:
            userinput = int(input("Choose: " ))
            print("")
            if 0<userinput<count+1: return userinput
            print("\nChoose a number between 1 and " + str(count))
            return -1

        except ValueError:
            print("Invalid input")
            return -1

    def addCredential(self, user):
        website = input("Website: ")
        username = input("Username: ")
        password = getpass.getpass("Password: " , echo_char="*")
        try:
            self.cs.addCredentials(user, website, username, password)
            print(f"✅ New credential for {website} saved successfully\n")
        except ValueError as e:
            print(f"❌ {e}\n")

    def editViewedCredential(self, user, website):
        print("1. Website\n2. Username\n3. Password\n4. Cancel")
        inp = self.checkNumInput(4)
        if inp==-1: return
        val = []
        try:
            match inp:
                case 1:
                    new_website = input("New website name: ")
                    self.cs.editCredentialsWebsite(user, website, new_website)
                    val = [0, new_website]
                case 2:
                    username = input("New username: ")
                    self.cs.editCredentialsUsername(user, website,username)
                    val = [1, username]
                case 3:
                    pw = getpass.getpass("New password: ", echo_char="*")
                    self.cs.editCredentialsPassword(user, website, pw)
                    val = [2, pw]
            if 0<inp<4:
                print(f"✅ Credential for {website} saved successfully")
        except ValueError as e:
            print(f"❌ {e}")
        return val

    def viewCredentials(self, user):
        websites = self.cs.getWebsites(user)
        if websites is None:
            print(f"User {user} has 0 credentials\n")
            return
        l = len(websites)
        while l>0:
            for i in range(1,l+1):
                print(str(i) + ". "+ websites[i-1][0])
            print("\n" + str(l+1) + ". Go back")

            inp = self.checkNumInput(l+1)
            if inp==l+1 or inp==-1: return
            ind = inp-1
            website = websites[ind][0]
            cred = self.cs.getCredByWebsite(user, website)
            while True:
                print("\nWebsite: " + website + "\nUsername: " + cred[1] + "\nPassword: " + cred[2])
                print("\n1. Edit\n2. Delete\n3. Go back")
                inp = self.checkNumInput(3)
                if inp==-1: continue
                match inp:
                    case 1:
                        val = self.editViewedCredential(user, website)
                        if len(val)>1:
                            cred[val[0]]=val[1]
                    case 2:
                        try:
                            self.cs.deleteCredentials(user, website)
                            print("\n✅ Credentials deleted successfully")
                            websites.pop(ind)
                            l-=1
                            if l==0: return
                            break
                        except ValueError as e:
                            print(f"❌ {e}")
                            break
                    case 3: break

    def deleteCredentials(self, user):
        websites = self.cs.getWebsites(user)
        if websites is None:
            print(f"User {user} has 0 credentials\n")
            return
        l = len(websites)
        while l>0:
            for i in range(1,l+1):
                print(str(i) + ". "+ websites[i-1][0])
            print("\n" + str(l+1) + ". Go back")

            while l>0:
                inp = self.checkNumInput(l+1)
                if inp==l+1: return
                if inp==-1: break
                try:
                    self.cs.deleteCredentials(user, websites[inp-1])
                    print("\n✅ Credentials deleted successfully")
                    websites.pop(inp-1)
                    l-=1
                except ValueError as e:
                    print(f"❌ {e}")

    def deleteUser(self, user):
        inp = input("Are you sure (y/n)? ").lower()
        return user if inp=="y" else None

    def showMenu(self, username):
        options = ["Add Credentials", "View Credentials", "Delete Credentials", "Delete user", "Logout"]
        while True:
            for i in range(1, len(options)+1):
                print(str(i)+". "+options[i-1])
            inp = self.checkNumInput(len(options))
            if inp==-1: continue
            match inp:
                case 1: self.addCredential(username)
                case 2: self.viewCredentials(username)
                case 3: self.deleteCredentials(username)
                case 4:
                    res = self.deleteUser(username)
                    if res is not None:
                        return res
                case 5: break