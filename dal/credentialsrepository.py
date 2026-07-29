from dal.credentialsDTO import CredentialsDTO

class CredentialsRepository:
    def __init__(self, dbconnection):
        self.db = dbconnection

    def dataToDTO(self, data):
        dtos = [CredentialsDTO(
                cred[0],
                cred[1],
                cred[2],
                cred[3],
                cred[4])
                    for cred in data]
        return dtos

    def getWebsites(self, user):
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT c.website FROM credentials c JOIN users u ON c.user_id = u.id WHERE u.username = ?",
            (user,)
        )
        return cursor.fetchall()

    def getCredByWebsite(self, user, website):
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT c.* FROM credentials c JOIN users u ON c.user_id=u.id WHERE u.username=? AND c.website=?",
            (user, website)
        )
        cred = cursor.fetchone()
        if cred is None:
            return None
        return (self.dataToDTO([cred]))[0]

    def getCredByUser(self, user):
        cursor = self.db.cursor()
        cursor.execute(
            """ SELECT c.id, c.user_id, c.website, c.username, c.password
                FROM credentials c
                JOIN users u ON c.user_id = u.id
                WHERE u.username = ?"""
        ,(user,))
        credentials_data = cursor.fetchall()
        return self.dataToDTO(credentials_data)

    def addCred(self, user, website, username, password):
        cursor = self.db.cursor()
        cursor.execute(
        """INSERT INTO credentials (user_id, website, username, password)
            SELECT id, ?, ?, ? FROM users WHERE username=?"""
                    ,(website, username, password, user)
                    )
        self.db.commit()
        return cursor.lastrowid

    def deleteCred(self, user, website):
        cursor = self.db.cursor()
        cursor.execute(
            "DELETE FROM credentials WHERE user_id=(SELECT id FROM users WHERE username=?) AND website=?",
            (user, website,))
        self.db.commit()
        return cursor.rowcount > 0

    def editCredentialsWebsite(self, user, oldwebsite, newwebsite):
        cursor = self.db.cursor()
        cursor.execute("""UPDATE credentials SET website=? WHERE
                       user_id=(SELECT id FROM users WHERE username=?) AND website=?""",
                       (newwebsite ,user, oldwebsite))
        self.db.commit()
        return cursor.rowcount > 0

    def editCredentialsUsername(self, user, website, username):
        cursor = self.db.cursor()
        cursor.execute("""UPDATE credentials SET username=? WHERE
                       user_id=(SELECT id FROM users WHERE username=?) AND website=?""",
                       (username ,user, website))
        self.db.commit()
        return cursor.rowcount > 0

    def editCredentialsPassword(self, user, website, pw):
        cursor = self.db.cursor()
        cursor.execute("""UPDATE credentials SET password=? WHERE
                       user_id=(SELECT id FROM users WHERE username=?) AND website=?""",
                       (pw ,user, website))
        self.db.commit()
        return cursor.rowcount > 0