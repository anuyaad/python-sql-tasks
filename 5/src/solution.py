import psycopg2
from psycopg2.extras import DictCursor


conn = psycopg2.connect('postgresql://postgres:@localhost:5432/test_db')


# BEGIN (write your solution here)
def create_post(connection, post_data):
    sql = """
    INSERT INTO posts (title, content, author_id)
    VALUES (%s, %s, %s)
    RETURNING id;
    """
    with connection.cursor() as cursor:
        cursor.execute(sql, (
            post_data['title'],
            post_data['content'],
            post_data['author_id']
        ))
        post_id = cursor.fetchone()[0]
        connection.commit()
        return post_id

def add_comment(connection, comment_data):
    sql = """
    INSERT INTO comments (post_id, author_id, content)
    VALUES (%s, %s, %s)
    RETURNING id;
    """
    with connection.cursor() as cursor:
        cursor.execute(sql, (
            comment_data['post_id'],
            comment_data['author_id'],
            comment_data['content']
        ))
        comment_id = cursor.fetchone()[0]
        connection.commit()
        return comment_id

def get_latest_posts(connection, n):
    posts_sql = """
    SELECT id, title, content, author_id, created_at
    FROM posts
    ORDER BY created_at DESC
    LIMIT %s;
    """
    
    results = []
    
    with connection.cursor(cursor_factory=DictCursor) as cursor:
        cursor.execute(posts_sql, (n,))
        posts = cursor.fetchall()
        
        if not posts:
            return []

        post_ids = [p['id'] for p in posts]
        
        comments_sql = """
        SELECT id, post_id, author_id, content, created_at
        FROM comments
        WHERE post_id IN %s
        ORDER BY post_id, created_at;
        """
        
        cursor.execute(comments_sql, (tuple(post_ids),))
        all_comments = cursor.fetchall()
        
        comments_by_post = {}
        for comment in all_comments:
            pid = comment['post_id']
            if pid not in comments_by_post:
                comments_by_post[pid] = []
            
            comments_by_post[pid].append(dict(comment))

    for post in posts:
        post_dict = dict(post)
        post_id = post_dict['id']
        
        post_dict['comments'] = comments_by_post.get(post_id, [])
        
        results.append(post_dict)
        
    return results
# END
