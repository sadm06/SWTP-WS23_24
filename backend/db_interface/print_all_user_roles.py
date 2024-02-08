# prints all user roles witch is not 99 in the database
# 99 is the default role id for guests
import sqlite3

def get_user_roles(db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        # sql query to get all user roles
        cursor.execute('''
            SELECT User.username, Role.is_admin, Role.is_guest, Role.is_user
            FROM User
            JOIN Role ON User.role_id = Role.role_id
            WHERE User.role_id != 99
        ''')
        # get all user roles as a list
        rows = cursor.fetchall()
        conn.close()

        # if no user roles found, return None else print all user roles
        if rows:
            #print("Ergebnisse:")
            for row in rows:
                username, is_admin, is_guest, is_user = row
                #print(f"Username: {username}, is_admin: {is_admin}, is_guest: {is_guest}, is_user: {is_user}")
        else:
            print("Keine Ergebnisse gefunden.")
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Abrufen der Daten: {e}")
