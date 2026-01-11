import psycopg2
from psycopg2.extras import execute_values

conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def batch_insert(conn, products):
    """Массово добавляет товары в базу данных"""
    with conn.cursor() as cursor:
        values = [(product['name'], product['price'], product['quantity']) 
                 for product in products]
        
        execute_values(
            cursor,
            "INSERT INTO products (name, price, quantity) VALUES %s",
            values,
            template="(%s, %s, %s)"
        )
    conn.commit()


def get_all_products(conn):
    """Возвращает все товары, отсортированные по цене по убыванию"""
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM products ORDER BY price DESC")
        return cursor.fetchall()
# END
