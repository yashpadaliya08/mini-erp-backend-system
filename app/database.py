import psycopg2

conn = psycopg2.connect(
    host="localhost",
    database="erp_db",
    user="postgres",
    password="admin"
)

cur = conn.cursor()