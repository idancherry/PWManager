from dal.userDTO import UserDTO

class UserRepository:
    def __init__(self, dbconnection):
        self.db = dbconnection

    def getByUsername(self, username):
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT * FROM users WHERE username=?",
            (username,)
        )
        userdata = cursor.fetchone()

        if userdata is None:
            return None
        return UserDTO(userdata[0], userdata[1], userdata[2])

    def save(self, username, password):
        cursor = self.db.cursor()
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, password)
        )
        self.db.commit()
        return cursor.lastrowid

    def exists(self, username):
        cursor = self.db.cursor()
        cursor.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        )
        return cursor.fetchone() is not None

    def deleteUser(self, username):
        cursor = self.db.cursor()
        cursor.execute("DELETE FROM users WHERE username=?", (username,))
        self.db.commit()
        return cursor.rowcount > 0