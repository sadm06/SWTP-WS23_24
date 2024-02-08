# checks the transferred role name and then inserts the corresponding role into the role table. 
# updates the role_id of the inserted role in the User table

import sqlite3

def update_role_in_user(user_id, role, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        role_id = None
        # check if role is admin, guest, or user
        if role.lower() == 'admin':
            cursor.execute('''
                INSERT INTO Role (is_admin, is_guest, is_user)
                VALUES (1, 0, 0)
            ''')
            # get the id of the inserted role
            role_id = cursor.lastrowid
            
            # update the role_id in the User table
            cursor.execute('''
                UPDATE User
                SET role_id = ?
                WHERE user_id = ?
            ''', (role_id, user_id))
        # check if role is guest or user    
        elif role.lower() == 'guest':
            cursor.execute('''
                INSERT INTO Role (is_admin, is_guest, is_user)
                VALUES (0, 1, 0)
            ''')
            # get the id of the inserted role
            role_id = cursor.lastrowid

            cursor.execute('''
                UPDATE User
                SET role_id = ?
                WHERE user_id = ?
            ''', (role_id, user_id))
        # check if role is user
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
        # if role is not admin, guest, or user, return -1
        if role_id is not None:
            conn.commit()
            conn.close()

            #print(f"Rolle '{role}' erfolgreich aktualisiert. ID: {role_id} für User ID: {user_id}")
            return role_id
        else:
            #print("Ungültige Rolle.")
            return -1
    # error handling if connection to database fails
    except sqlite3.Error as e:
        print(f"Fehler beim Aktualisieren der Rolle: {e}")
        return -2
