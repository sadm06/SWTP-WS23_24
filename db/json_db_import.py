import requests
import json
import sqlite3
from datetime import datetime

# Basis-URL für den Abruf der Daten
base_url = "https://www.thm.de/organizer/de/?option=com_organizer&view=Subjects&programID={studiengang}&format=json&organizationID=14"

# Verbindung zur SQLite-Datenbank herstellen 
conn = sqlite3.connect('Studytrackr.db') 
cursor = conn.cursor()

#############only for testing############
# falls NOT NULL muss Wert geschrieben werden
course_of_study_id = 1
module_requirements_id = 1
studyPlan_id = 1
user_id = 1
grade_id = 1
ss_flag = 1 
ws_flag = 1
sws = 1
#date = '2023-12-31'  # Beispiel-Datumsformat: 'YYYY-MM-DD'
#############only for testing############

studiengang_list = [1]  # BA Informatik PO 210
for studiengang in studiengang_list:
    try:
        current_url = base_url.format(studiengang=studiengang)
        
        response = requests.get(current_url)

        if response.status_code == 200:
            json_data = response.json()

            for entry_key, entry_value in json_data.items():
                module_id = entry_value.get('id')
                name = entry_value.get('name')
                moduleCode = entry_value.get('code')
                ects = entry_value.get('creditPoints')
                profSurname = entry_value.get('surname')
                profForename = entry_value.get('forename')
                profTitle = entry_value.get('title')
                
                cursor.execute('SELECT module_id FROM Module WHERE module_id = ?', (module_id,))
                existing_module = cursor.fetchone()

                if not existing_module:
                    current_date = datetime.now().strftime('%Y-%m-%d')
                    cursor.execute('''
                        INSERT INTO Module (
                            module_id, module_name, course_of_study_id, module_requirements_id,
                            studyPlan_id, user_id, grade_id, ss_flag, ws_flag, ects, sws, date,
                            profForename, profSurname, profTitle, moduleCode
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', (
                        module_id, name, course_of_study_id, module_requirements_id, studyPlan_id,
                        user_id, grade_id, ss_flag, ws_flag, ects, sws, current_date,
                        profForename, profSurname, profTitle, moduleCode
                    ))

                    conn.commit()
                else:
                    current_date = datetime.now().strftime('%Y-%m-%d')
                    cursor.execute('''
                        UPDATE Module
                        SET date = ?
                        WHERE module_id = ?
                    ''', (current_date, module_id))

                    conn.commit()
                    print(f"Module ID {module_id} bereits vorhanden und Datum aktualisiert.")

            #print(f"JSON-Daten für Studiengang {studiengang}:")
            #print(json.dumps(json_data, indent=4))

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
