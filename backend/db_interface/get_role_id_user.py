import sqlite3

def get_user_roles_by_id(user_id, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die Rolleninformationen basierend auf der user_id zu erhalten
        query = '''
            SELECT u.username,
                   r.role_id,
                   CASE WHEN r.is_admin = 1 THEN 'admin'
                        WHEN r.is_guest = 1 THEN 'guest'
                        WHEN r.is_user = 1 THEN 'user'
                        ELSE 'unknown' END AS role
            FROM User u
            INNER JOIN Role r ON u.role_id = r.role_id
            WHERE u.user_id = ?
        '''
        cursor.execute(query, (user_id,))
        user_roles = cursor.fetchall()

        if user_roles:
            return user_roles
        else:
            return None

    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
        return None
