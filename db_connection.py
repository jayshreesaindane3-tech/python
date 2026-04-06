import psycopg2
import psycopg2.extras     #lets rows come back as dicts

DB_HOST ="localhost"
DB_PORT = 5432
DB_NAME= "Source_DB"
DB_USER= "source_user"
DB_PASSWORD= ""


#function to create connection to database

def get_connection():
    
    #opens and returns a connection to postgresql
    connection = psycopg2.connect(
        host = DB_HOST,
        port = DB_PORT,
        dbname = DB_NAME,
        user = DB_USER,
        password = DB_PASSWORD
        
    )
    
    return connection



if __name__ =="__main__":
    try:
        
        conn =get_connection()
        print("connected to postgresql")
        conn.close()
        
    except Exception as e:
        print(f"failed:{e}")    