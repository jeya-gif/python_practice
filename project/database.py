import pyodbc

SERVER = 'MIRAL\\SQLEXPRESS'
DATABASE = 'MyDatabase'

def get_db_connection():
    conn = pyodbc.connect(
        'DRIVER={SQL Server};'
        f'SERVER={SERVER};'
        f'DATABASE={DATABASE};'
        'Trusted_Connection=yes;'
    )
    return conn 