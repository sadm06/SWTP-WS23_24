# Enables easy access to the list of all table names in the database
import sqlite3

def print_tables(db_path):
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # Call up tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        tables_list = [table[0] for table in tables]

        # Error handling if connection to database fails
        conn.close()

        return tables_list

    except sqlite3.Error as e:
        return f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}"
