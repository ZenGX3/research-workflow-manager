import mysql.connector
import os

# MySQL Database Configuration
DB_CONFIG = {
    'host': os.environ.get('DB_HOST', 'localhost'),
    'user': os.environ.get('DB_USER', 'root'),
    'password': os.environ.get('DB_PASSWORD', 'soham3217'),
    'database': os.environ.get('DB_NAME', 'research_workflow')
}

def insert_data():
    """Insert data into the database"""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        with open('project_insertions.sql', 'r') as f:
            sql_script = f.read()
        
        sql_commands = sql_script.split(';')

        for command in sql_commands:
            if command.strip():
                cursor.execute(command)

        conn.commit()
        cursor.close()
        conn.close()
        print("Data insertion successful!")
    except mysql.connector.Error as err:
        print(f"Data insertion error: {err}")

if __name__ == '__main__':
    insert_data()
