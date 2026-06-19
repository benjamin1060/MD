import psycopg2
from pgvector.psycopg2 import register_vector

def get_connection():
    db_host = 'localhost'
    db_port = '5432'
    db_name = 'vector_db'
    db_user = 'admin'
    db_password = 'admin123456'

    # Thiết lập kết nối với cơ sở dữ liệu PostgreSQL
    connection = psycopg2.connect(
        host=db_host,
        port=db_port,
        dbname=db_name,
        user=db_user,
        password=db_password
    )

    # Đăng ký kiểu dữ liệu vector để hỗ trợ các truy vấn liên quan đến vector trong cơ sở dữ liệu
    register_vector(connection)
    
    return connection
