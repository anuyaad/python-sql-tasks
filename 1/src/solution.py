import psycopg2

conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def add_movies(conn):
    """Добавляет два фильма в таблицу movies"""
    try:
        with conn.cursor() as cursor:
            cursor.executemany(
                "INSERT INTO movies (title, release_year, duration) VALUES (%s, %s, %s)",
                [
                    ('Godfather', 1972, 175),
                    ('The Green Mile', 1999, 189)
                ]
            )
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e


def get_all_movies(conn):
    """Возвращает список всех фильмов из таблицы movies"""
    try:
        with conn.cursor() as cursor:
            cursor.execute("SELECT * FROM movies ORDER BY id")
            return cursor.fetchall()
    except Exception as e:
        raise e
# END
