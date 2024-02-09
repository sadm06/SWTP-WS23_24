# import json objects of the entries in the modules table

import requests
import json
import sqlite3
from datetime import datetime

# Basic URL for retrieving the data
base_url = "https://www.thm.de/organizer/de/?option=com_organizer&view=Subjects&programID={studiengang}&format=json&organizationID=14"

# Establishing a connection to the SQLite database
conn = sqlite3.connect('Studytrackr.db')
cursor = conn.cursor()

# test data to fulfill NOT NULL constraint
ss_flag = 1
ws_flag = 1
sws = 1

studiengang_list = [1]  # BA Informatik PO 210
for studiengang in studiengang_list:
    try:
        # get json data from url
        current_url = base_url.format(studiengang=studiengang)
        response = requests.get(current_url)
        # check if status code is 200
        if response.status_code == 200:
            json_data = response.json()
            # loop through json data
            for entry_key, entry_value in json_data.items():
                # name, module_code, ects, profSurname, profForename, profTitle
                name = entry_value.get('name')
                module_code = entry_value.get('code')  
                ects = entry_value.get('creditPoints')
                profSurname = entry_value.get('surname')
                profForename = entry_value.get('forename')
                profTitle = entry_value.get('title')
                # check if module already exists
                cursor.execute('SELECT module_code FROM Module WHERE module_code = ?', (module_code,))
                existing_module = cursor.fetchone()
                # if module doesn't exist, insert it
                if not existing_module:
                    current_date = datetime.now().strftime('%Y-%m-%d')
                    cursor.execute('''
                        INSERT INTO Module (
                            module_code, ss_flag, ws_flag, ungraded_flag,
                            ects, sws, module_name, date, profForename, profSurname, profTitle
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        module_code, ss_flag, ws_flag, 0, # ungraded_flag auf 0 gesetzt  
                        ects, sws, name, current_date, profForename, profSurname, profTitle
                    ))

                    conn.commit()
                # else, update the date    
                else:
                    current_date = datetime.now().strftime('%Y-%m-%d')
                    cursor.execute('''
                        UPDATE Module
                        SET date = ?
                        WHERE module_code = ?
                    ''', (current_date, module_code))

                    conn.commit()
                    print(f"Module Code {module_code} bereits vorhanden und Datum aktualisiert.")
        # else, print error message if status code is not 200
        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")
    # error handling if sql query fails
    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
