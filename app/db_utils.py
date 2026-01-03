import psycopg2
import sys

def connect_to_postgres():
    conn = None
    try:
        # Connection parameters
        conn = psycopg2.connect(
            host="localhost",
            database="product_mgmnt", # replace with your database name
            user="postgres", # replace with your username
            password="1234", # replace with your password
            port=5432 # default port for PostgreSQL
        )
        print("Connection to the PostgreSQL database established successfully.")
        return conn

    except psycopg2.DatabaseError as e:
        print(f"Database error: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"An error occurred: {e}")
        sys.exit(1)

def close_connection(conn):
    if conn is not None:
        conn.close()
        print("Database connection closed.")

if __name__ == '__main__':
    connection = connect_to_postgres()
    # You can perform database operations here using the 'connection' object
    # For example, to fetch the PostgreSQL version:
    if connection:
        cursor = connection.cursor()
        cursor.execute('SELECT version()')
        db_version = cursor.fetchone()
        print(f"PostgreSQL database version: {db_version}")
        cursor.close()
        close_connection(connection)
