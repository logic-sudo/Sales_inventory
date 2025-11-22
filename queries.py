import sqlite3

conn = sqlite3.connect("sales.db")
cur = conn.cursor()

def top_5_products():
    cur.execute('''
        SELECT p.name, SUM(s.quantity) AS total_sold
        FROM Sales s
        JOIN Products p ON s.product_id = p.product_id
        GROUP BY s.product_id
        ORDER BY total_sold DESC
        LIMIT 5
    ''')
    return cur.fetchall()

def monthly_revenue():
    cur.execute('''
        SELECT SUBSTR(sale_date, 1, 7) AS month, SUM(s.quantity * p.price) AS revenue
        FROM Sales s
        JOIN Products p ON s.product_id = p.product_id
        GROUP BY month
        ORDER BY month
    ''')
    return cur.fetchall()

def out_of_stock():
    cur.execute('SELECT name, stock FROM Products WHERE stock < 20')
    return cur.fetchall()
