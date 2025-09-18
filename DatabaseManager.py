import sqlite3

class DatabaseManager:
    # db connection and cursor
    def __init__(self, db_name= "inventory.db"):
        self.conn = sqlite3.connect(db_name)
        self.cursor = self.conn.cursor()
        self.create_table()

        # create table if not exists
    def create_table(self):
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS inventory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
        ''')
        self.conn.commit()
     #get data from db
    def get_items(self, search_text=""):
        query = "SELECT * FROM inventory"
        params = []
        if search_text:
            query += " WHERE name LIKE ?"
            params.append(f"%{search_text}%")

        self.cursor.execute(query, params)
        return self.cursor.fetchall()
    
    # add item to db
    def add_item(self, name, quantity, price):
        try:
            self.cursor.execute('''
                INSERT INTO inventory (name, quantity, price)
                VALUES (?, ?, ?)
            ''', (name, quantity, price))
            self.conn.commit()
            return True, None 
        except sqlite3.Error as e:
            return False, str(e)
        
    # update item in db
    def update_item(self, item_id, name, quantity, price):
        try:
            self.cursor.execute('''
                UPDATE inventory
                SET name = ?, quantity = ?, price = ?
                WHERE id = ?
            ''', (name, quantity, price, item_id))
            self.conn.commit()
            return True, None 
        except sqlite3.Error as e:
            return False, str(e)
        
    # delete item from db
    def delete_item(self, item_id):
        try:
            self.cursor.execute('''
                DELETE FROM inventory
                WHERE id = ?
            ''', (item_id,))
            self.conn.commit()
            return True, None 
        except sqlite3.Error as e:
            return False, str(e)
        
    # close db connection
    def close(self):
        if self.conn:
            self.conn.close()
  