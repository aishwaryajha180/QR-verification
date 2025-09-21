import sqlite3

class DatabaseHandler:
    def __init__(self, db_path='database.db'):
        self.db_path = db_path
        self.conn = sqlite3.connect(self.db_path)
        self.create_table()
    
    def create_table(self):
        with self.conn:
            self.conn.execute('''CREATE TABLE IF NOT EXISTS certificates (
                                 id TEXT PRIMARY KEY, 
                                 name TEXT, 
                                 data BLOB)''')
    
    def save_certificate(self, cert_id, name, data):
        with self.conn:
            try:
                self.conn.execute(
                    "INSERT INTO certificates (id, name, data) VALUES (?, ?, ?)", 
                    (cert_id, name, data)
                )
            except sqlite3.IntegrityError as e:
                print(f"Error saving certificate: {e}")
    
    def get_certificate(self, cert_id):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM certificates WHERE id = ?", (cert_id,))
        return cur.fetchone()
    
    def close(self):
        if self.conn:
            self.conn.close()
