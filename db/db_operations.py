import sqlite3

def fetch_module_names():
    # Verbindung zur SQLite-Datenbank herstellen 
    conn = sqlite3.connect('Studytrackr.db') 
    cursor = conn.cursor()

    # SQL-Abfrage für den Abruf der Namen aus der Tabelle Module
    cursor.execute('SELECT module_name FROM Module')

    # Alle Namen aus der Tabelle Module abrufen und zurückgeben
    names = cursor.fetchall()

    # Verbindung zur Datenbank schließen
    conn.close()

    return [name[0] for name in names]  # Hier werden die Namen in einer Liste zurückgegeben

# Testcode: Wenn diese Datei direkt ausgeführt wird, sollen die Modulnamen ausgegeben werden
if __name__ == "__main__":
    names = fetch_module_names()
    for name in names:
        print(name)


#######################################

#Aufruf in anderen Skripten:

# from db_operations import fetch_module_names

# Namen aus der Datenbank abrufen
#names = fetch_module_names()

# Namen auf der Konsole ausgeben
#for name in names:
    #print(name)

###################################### 