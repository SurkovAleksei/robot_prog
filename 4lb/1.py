import sqlite3
from inp import insert_sample_data, add_product

    
def create_table(cur, conn):
    cur.execute('DROP TABLE IF EXISTS company_data')

    cur.execute('''
        CREATE TABLE company_data (
            product_id INTEGER PRIMARY KEY,
            product_name VARCHAR(255),
            category VARCHAR(255),
            current_stock INTEGER,
            min_stock INTEGER
        )
    ''')
    conn.commit()
    
with sqlite3.connect('company_data.db', check_same_thread=False) as conn:
    cur = conn.cursor()
    create_table(cur, conn)
    # Вставка данных
    insert_sample_data(cur, conn)
    conn.commit()

        

        
