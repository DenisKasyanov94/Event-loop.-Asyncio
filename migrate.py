import sqlite3
import os
from config import DB_CONFIG


def create_database():
    db_path = DB_CONFIG['sqlite']['db_path']

    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS characters (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            birth_year TEXT,
            eye_color TEXT,
            gender TEXT,
            hair_color TEXT,
            homeworld TEXT,
            mass TEXT,
            skin_color TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()

    print("Database created:", db_path)
    print("Table 'characters' created")
    return db_path


if __name__ == "__main__":
    db_path = create_database()
    print("Database file location:", os.path.abspath(db_path))