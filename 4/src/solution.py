import psycopg2
from psycopg2.extras import DictCursor


conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def get_order_sum(connection, month):
    sql_query = """
    SELECT 
        c.customer_name, 
        SUM(o.total_amount) AS total_spent
    FROM 
        orders o
    JOIN 
        customers c ON o.customer_id = c.customer_id
    WHERE 
        EXTRACT(MONTH FROM o.order_date) = %s
    GROUP BY 
        c.customer_name
    ORDER BY 
        total_spent ASC;  -- ИЗМЕНЕНО: Сортировка по возрастанию суммы
    """
    
    with connection.cursor(cursor_factory=DictCursor) as cursor:
        cursor.execute(sql_query, (month,))
        results = cursor.fetchall()
    
    output_lines = []
    for row in results:
        line = f"Покупатель {row['customer_name']} совершил покупок на сумму {int(row['total_spent'])}"
        output_lines.append(line)
        
    return "\n".join(output_lines)
# END
