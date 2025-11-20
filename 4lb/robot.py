import sqlite3

def create_table_robot(cur, conn):
    cur.execute('DROP TABLE IF EXISTS restock_list')

    cur.execute('''
        CREATE TABLE IF NOT EXISTS restock_list (
            product_id INTEGER PRIMARY KEY,
            product_name TEXT,
            category TEXT,
            current_stock INTEGER,
            min_stock INTEGER,
            to_order INTEGER
        )
    ''')
    conn.commit()

def insert_sample_data(cur, conn, fin):
    """Вставка готовых данных"""
    
    # Вставка данных
    cur.executemany('''
        INSERT INTO restock_list 
        (product_id, product_name, category, current_stock, min_stock, to_order)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', fin)
    conn.commit()
      
with sqlite3.connect('company_data.db') as conn:
    cur = conn.cursor()
    create_table_robot(cur, conn)
    
    cur.execute('''
        SELECT product_id, product_name, category, current_stock, min_stock
        FROM company_data
        WHERE current_stock <= min_stock
    ''')
    
    
    defitsit_product = cur.fetchall()
    print(defitsit_product)
    fin = []
    fin_object = []
    for product in defitsit_product:
        #print(product)
        #(21, 'iPhone 15', '�����������', 4, 10)
        count = product[4] * 2 - product[3]
        #print(count)
        fin_object = [product[0], product[1], product[2], product[3], product[4], count]
        fin.append(fin_object)
        print(fin_object)
        print(fin)
        
    insert_sample_data(cur, conn, fin)
    