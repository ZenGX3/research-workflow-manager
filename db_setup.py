import mysql.connector
import os

# MySQL Database Configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'soham3217'),
    'database': os.environ.get('DB_NAME', 'research_workflow')
}

def setup_database():
    """Setup the database"""
    try:
        conn = mysql.connector.connect(
            host=DB_CONFIG['host'],
            user=DB_CONFIG['user'],
            password=DB_CONFIG['password']
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {DB_CONFIG['database']}")
        conn.database = DB_CONFIG['database']

        with open('research_paper.sql', 'r') as f:
            sql_script = f.read()
        
        sql_commands = sql_script.split(';')

        for command in sql_commands:
            if command.strip():
                cursor.execute(command)

        conn.commit()
        cursor.close()
        conn.close()
        print("Database setup successful!")
    except mysql.connector.Error as err:
        print(f"Database setup error: {err}")

if __name__ == '__main__':
    setup_database()
