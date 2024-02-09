# set the 'sws' for each module
import sqlite3
import os

db_path = 'Studytrackr.db'

def update_sws_by_module_code(module_data, db_path):
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()

        # SQL-Abfrage, um die 'sws' zu aktualisieren
        query = '''
            UPDATE Module
            SET sws = ?
            WHERE module_code = ?
        '''

        # Iterate over the passed module_data and update the 'sws'
        for code, sws in module_data:
            cursor.execute(query, (sws, code))

        # commit changes
        conn.commit()

        print("Update erfolgreich durchgeführt.")
    # error handling if sql query fails
    except sqlite3.Error as e:
        print(f"Fehler beim Zugriff auf die SQLite-Datenbank: {e}")
    # allways close connection wether error or not
    finally:
        # Schließe die Verbindung zur Datenbank
        conn.close()

# sws for each module
module_data_to_update = [
    ("BA1004", 2),
    ("BA1005", 2),
    ("BA2001", 2),
    ("BI1012", 4),
    ("BI1016", 6),
    ("BI1017", 6),
    ("BI2004", 4),
    ("BI2024", 4),
    ("BI2025", 4),
    ("CS1013", 6),
    ("CS1014", 4),
    ("CS1016", 6),
    ("CS1017", 6),
    ("CS1018", 4),
    ("CS1019", 6),
    ("CS1020", 6),
    ("CS1021", 4),
    ("CS1022", 6),
    ("CS1023", 4),
    ("CS1024", 4),
    ("CS1025", 2),
    ("CS1028", 4),
    ("CS2011", 4),
    ("CS2012", 4),
    ("CS2015", 4),
    ("CS2016", 6),
    ("CS2018", 4),
    ("CS2019", 4),
    ("CS2020", 4),
    ("CS2021", 6),
    ("CS2022", 4),
    ("CS2023", 6),
    ("CS2301", 4),
    ("CS2304", 4),
    ("CS2306", 4),
    ("CS2313", 4),
    ("CS2315", 4),
    ("CS2320", 4),
    ("CS2327", 4),
    ("CS2330", 4),
    ("CS2331", 4),
    ("CS2333", 4),
    ("CS2334", 4),
    ("CS2335", 4),
    ("CS2339", 4),
    ("CS2345", 4),
    ("CS2348", 4),
    ("CS2349", 4),
    ("CS2350", 4),
    ("CS2351", 4),
    ("CS2352", 4),
    ("CS2353", 4),
    ("CS2355", 4),
    ("CS2356", 4),
    ("CS2358", 4),
    ("CS2360", 4),
    ("CS2361", 4),
    ("CS2362", 4),
    ("CS2363", 4),
    ("CS2364", 4),
    ("CS2365", 4),
    ("CS2368", 4),
    ("CS2369", 4),
    ("CS2370", 4),
    ("CS2371", 4),
    ("CS2372", 4),
    ("CS2373", 4),
    ("CS2374", 4),
    ("CS2376", 4),
    ("CS2377", 4),
    ("CS2378", 4),
    ("CS2379", 4),
    ("CS3004", 2),
    ("CS3005", 2),
    ("CS3006", 2),
    ("EB2000", 4),
    ("EB2002", 4),
    ("EB2003", 4),
    ("EB2005", 4),
    ("EB2006", 4),
    ("EB2507", 2),
    ("EB2510", 4),
    ("II1001", 4),
    ("II1002", 6),
    ("II1003", 4),
    ("II1004", 4),
    ("II1005", 4),
    ("II1006", 4),
    ("II2002", 4),
    ("II2004", 4),
    ("II2005", 2),
    ("II2006", 2),
    ("II2008", 4),
    ("II2009", 4),
    ("II2010", 4),
    ("II2014", 4),
    ("II2018", 4),
    ("II2019", 4),
    ("II2020", 4),
    ("II2021", 4),
    ("II2023", 4),
    ("II2024", 4),
    ("II2025", 4),
    ("II2026", 4),
    ("II2027", 4),
    ("II2030", 4),
    ("IT2000", 6),
    ("IT2001", 4),
    ("IT2003", 4),
    ("MN1007", 6),
    ("MN1008", 4),
    ("MN1009", 4),
    ("MN1011", 4),
    ("MN1017", 4),
    ("SK1005", 2),
    ("SK1007", 2),
    ("SK2007", 2),
    ("SK2013", 4),
    ("SK2017", 4),
    ("SK2020", 2),
    ("SK2022", 4),
    ("SK2032", 2),
    ("SK2033", 2),
    ("SK2034", 2),
    ("SK2035", 2),
    ("SK2037", 2)
]

# Call function to update 'sws'
update_sws_by_module_code(module_data_to_update, db_path)
