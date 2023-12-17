import requests
import sqlite3

# Basis-URL für den Abruf der Daten
base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

user_id = 1 ### for testing
module_id = 1 ### for testing
university_id = 1 ## for testing
course_of_study_id_parent = 1 ### for testing
#degree = 'Bachelor of Science'### for testing
etc_total = 180 ### for testing
number_modules_value = 10 ### for testing 

def replace_degree(degree_text):
    if 'B.Sc.' in degree_text:
        return 'Bachelor of Science'
    elif 'M.Sc.' in degree_text:
        return 'Master of Science'
    else:
        return 'None'

# Liste von verschiedenen Werten für den Parameter "studiengang"
studiengang_list = [1]  # Hier kann man die verschiedenen Module von Studiengängen hinzufügen
for studiengang in studiengang_list:
    try:
        # Aktuelle URL mit dem aktuellen Studiengang erstellen
        current_url = base_url.format(studiengang=studiengang)
        
        # JSON-Daten von der aktuellen URL abrufen
        response = requests.get(current_url)

        # Überprüfen, ob die Anfrage erfolgreich war (Statuscode 200)
        if response.status_code == 200:
            # JSON-Daten aus der Antwort extrahieren
            json_data = response.json()

            conn = sqlite3.connect('Studytrackr.db') 
            cursor = conn.cursor()

            # Wenn die Daten in Form einer Liste zurückkommen
            if isinstance(json_data, list):
                for entry in json_data:
                    if 'value' in entry and 'text' in entry:
                        value = entry['value']
                        text = entry['text']
                        #Überprüfung und Wertzuweisung für degree
                        new_degree = replace_degree(text)
                        
                        insert_query = '''
                            INSERT INTO Course_of_study (
                                course_of_study_id, user_id, module_id, university_id,
                                course_of_study_id_parent, name, degree, etc_total, number_modules
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                        '''
                        # Daten einfügen, einschließlich module_id und dem überprüften degree
                        cursor.execute(insert_query,(
                            value, user_id, module_id, university_id,
                            course_of_study_id_parent, text, new_degree, etc_total, number_modules_value
                        ))

                        print(f"Eingefügt: ID: {value}, Studiengang: {text}")

            # Transaktion bestätigen und Verbindung schließen
            conn.commit()
            conn.close()

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
