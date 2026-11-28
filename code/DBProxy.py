import sqlite3


class DBProxy:

    def __init__(self, db_name: str):
        self.connection = sqlite3.connect(db_name)
        self.connection.execute('''
            CREATE TABLE IF NOT EXISTS score (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                score INTEGER NOT NULL,
                date TEXT NOT NULL
            )
        ''')

        self.connection.commit()

    def save(self, name: str, score: int, date: str):
        self.connection.execute(
            'INSERT INTO score (name, score, date) VALUES (?, ?, ?)',
            (name, score, date)
        )
        self.connection.commit()

    def retrieve_top10(self):
        cursor = self.connection.execute(
            'SELECT name, score, date FROM score '
            'ORDER BY score DESC, id ASC LIMIT 10'
        )
        return cursor.fetchall()

    def close(self):
        self.connection.close()
