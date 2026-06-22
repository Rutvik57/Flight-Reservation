import psycopg2
def get_connection():
    conn=psycopg2.connect(
              host="localhost",
              database="postgres",
              user="postgres",
              password="Rutvik2657"
         )
    return conn