import psycopg2

def get_connection():
    return psycopg2.connect(
        host="localhost",
        port="6543",
        database="library_management",
        user="postgres",
        password="5432"
    )
