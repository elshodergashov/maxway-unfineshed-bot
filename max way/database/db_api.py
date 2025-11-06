import sqlite3
class Database:
    def __init__(self, path_to_db="main.db"):
        self.path_to_db = path_to_db

    @property
    def connection(self):
        return sqlite3.connect(self.path_to_db)

    def execute(self, sql: str, parameters: tuple = None, fetchone=False, fetchall=False, commit=False):
        if not parameters:
            parameters = ()
        connection = self.connection
        connection.set_trace_callback(logger)
        cursor = connection.cursor()
        data = None
        cursor.execute(sql, parameters)

        if commit:
            connection.commit()
        if fetchall:
            data = cursor.fetchall()
        if fetchone:
            data = cursor.fetchone()
        connection.close()
        return data


    def create_category_table(self):
        sql = '''CREATE TABLE IF NOT EXISTS category (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(255) NOT NULL
        )'''
        self.execute(sql, commit=True)
    
    def create_products_table(self):
        sql = '''CREATE TABLE IF NOT EXISTS product (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name VARCHAR(255) NOT NULL,
            weight INTEGER NOT NULL,
            ingredients VARCHAR(500),
            price REAL NOT NULL,
            image VARCHAR(500) NOT NULL,
            category_id INTEGER,
            FOREIGN KEY (category_id) REFERENCES category(id)
        )'''
        self.execute(sql, commit=True)


        
# CATEGORY CRUD OPERATIONS
    def add_category(self, name: str) -> None:
        sql = """INSERT INTO category (name) VALUES (?)"""
        self.execute(sql, parameters=(name,), commit=True)
    
    def update_category(self,id: int, new_name: str) -> None:
        sql = '''UPDATE category SET name = ? WHERE id = ?'''
        self.execute(sql, parameters=(new_name, id), commit=True)
    
    def delete_category(self, id):
        sql = '''DELETE FROM category WHERE id = ?'''
        self.execute(sql, parameters=(id, ), commit=True)

    def select_categories(self) -> list:
        sql = '''SELECT * FROM category'''
        return self.execute(sql, fetchall=True)


    # PRODUCT CRUD OPERATIONS
    def add_product(self, name: str, weight: int, ingredients: str, price: float, image: str, category_id: int) -> None:
        sql = """INSERT INTO product (name, weight, ingredients, price, image, category_id) VALUES (?, ?, ?, ?, ?, ?)"""
        self.execute(sql, parameters=(name, weight, ingredients, price, image, category_id), commit=True)

    def delete_product(self, id):
        sql = '''DELETE FROM product WHERE id = ?'''
        self.execute(sql, parameters=(id,), commit=True)

    def select_products_by_category(self, category_id: int) -> list:
        sql = '''
        SELECT id, name FROM product WHERE category_id = ? = (SELECT id FROM category WHERE id = ?)
        
        
        
        '''
        return self.execute(sql, parameters=(category_id,), fetchall=True)

    
    def select_by_name(self, name: str) -> tuple:
        sql = '''SELECT * FROM  product where name = ?'''
            
            
            
            
def logger(statement):
    print(f"""
_____________________________________________________        
Executing: 
{statement}
_____________________________________________________
""")
    
db = Database()
db.create_category_table()
db.create_products_table()
