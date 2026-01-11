import psycopg2

conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def make_cars_table(conn):
    """Создает таблицу cars в базе данных"""
    with conn.cursor() as cursor:
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS cars (
                id SERIAL PRIMARY KEY,
                brand VARCHAR(255),
                model VARCHAR(255)
            )
        """)
    conn.commit()


def populate_cars_table(conn, cars):
    """Добавляет автомобили в таблицу cars"""
    with conn.cursor() as cursor:
        cursor.executemany(
            "INSERT INTO cars (brand, model) VALUES (%s, %s)",
            cars
        )
    conn.commit()


def get_all_cars(conn):
    """Возвращает все автомобили отсортированные по марке"""
    with conn.cursor() as cursor:
        cursor.execute("SELECT * FROM cars ORDER BY brand")
        return cursor.fetchall()
# END
