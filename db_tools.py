import mysql.connector

def conn():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="ecommerce"
    )

def read_products():
    c = conn()
    cur = c.cursor(dictionary=True)
    cur.execute("SELECT * FROM products")
    rows = cur.fetchall()
    cur.close()
    c.close()
    return rows


def insert_product(product_name, category, price):
    c = conn()
    cur = c.cursor()
    cur.execute(
        "INSERT INTO products (product_name, category, price) VALUES (%s, %s, %s)",
        (product_name, category, price)
    )
    c.commit()
    cur.close()
    c.close()
    return {"status": "product inserted"}


def update_product(product_id, product_name, category, price):
    c = conn()
    cur = c.cursor()
    cur.execute(
        "UPDATE products SET product_name=%s, category=%s, price=%s WHERE product_id=%s",
        (product_name, category, price, product_id)
    )
    c.commit()
    cur.close()
    c.close()
    return {"status": "product updated"}