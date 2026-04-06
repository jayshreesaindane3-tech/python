import psycopg2
import psycopg2.extras
from db_connection import get_connection

def add_task(title):
    connection = get_connection()
    
    #RealDictCursor : rows come back as dicts
    cursor = connection.cursor(
        cursor_factory=psycopg2.extras.RealDictCursor
    )
    
    cursor.execute(
       "Insert into tasks(title) values (%s) returning *",
       (title,) 
    )
    
    new_task = dict(cursor.fetchone())
    
    connection.commit()
    cursor.close()
    connection.close()
    return new_task 


def get_all_tasks():
    
    connection = get_connection()
    cursor = connection.cursor(
        cursor_factory= psycopg2.extras.RealDictCursor)
    
    cursor.execute("SELECT * FROM tasks ORDER BY created_at DESC")
    
    rows = [dict(row) for row in cursor.fetchall()]
    
    cursor.close()
    connection.close()
    return rows



if __name__=="__main__":
    
    t1 = add_task("buy groceries")
    t2 = add_task("morning run")
    
    #read them back
    
    print("\nAll tasks:")
    
    for task in get_all_tasks():
        print(f"  #{task['id']} [{task['status']}] {task['title']}")