from dal.userrepository import UserRepository
from domain.usermanager import UserManager
from presentation.cli import CLI
from service.userservice import UserService
from dal.database import DatabaseManager
from dal.credentialsrepository import CredentialsRepository
from domain.credentialsmanager import CredentialsManager
from service.credentialsservice import CredentialsService

def main():
    db_manager = DatabaseManager()
    db_connection = db_manager.connect()

    userrepo = UserRepository(db_connection)
    credrepo = CredentialsRepository(db_connection)

    usermanager = UserManager(userrepo)
    credmanager = CredentialsManager(credrepo, encryption_key=None)

    userservice = UserService(usermanager)
    credservice = CredentialsService(credmanager)

    cli = CLI(userservice, credservice)

    cli.showMenu()

    db_connection.close()


if __name__=="__main__":
    main()