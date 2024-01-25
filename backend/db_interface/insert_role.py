# prüft den übergebenen Rollennamen und fügt dann die entsprechende Rolle in die Role-Tabelle ein. 
# aktualisiert die role_id der eingefügten Rolle in der Tablle User

import sqlite3

def update_role_in_user(user_id, role, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        role_id = None
        if role.lower() == 'admin':
            cursor.execute('''
                INSERT INTO Role (is_admin, is_guest, is_user)
                VALUES (1, 0, 0)
            ''')
            role_id = cursor.lastrowid
            
            cursor.execute('''
                UPDATE User
                SET role_id = ?
                WHERE user_id = ?
            ''', (role_id, user_id))
        elif role.lower() == 'guest':
            cursor.execute('''
                INSERT INTO Role (is_admin, is_guest, is_user)
                VALUES (0, 1, 0)
            ''')
            role_id = cursor.lastrowid
            
            cursor.execute('''
                UPDATE User
                SET role_id = ?
                WHERE user_id = ?
            ''', (role_id, user_id))
        elif role.lower() == 'user':
            cursor.execute('''
                INSERT INTO Role (is_admin, is_guest, is_user)
                VALUES (0, 0, 1)
            ''')
            role_id = cursor.lastrowid
            
            cursor.execute('''
                UPDATE User
                SET role_id = ?
                WHERE user_id = ?
            ''', (role_id, user_id))

        if role_id is not None:
            conn.commit()
            conn.close()

            #print(f"Rolle '{role}' erfolgreich aktualisiert. ID: {role_id} für User ID: {user_id}")
            return role_id
        else:
            #print("Ungültige Rolle.")
            return -1

    except sqlite3.Error as e:
        print(f"Fehler beim Aktualisieren der Rolle: {e}")
        return -2
