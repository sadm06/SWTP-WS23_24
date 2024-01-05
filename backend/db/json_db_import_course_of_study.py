# import json der Einträge in die Course_of_study tabelle
import requests
import sqlite3

# Basis-URL für den Abruf der Daten
base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

university_id = 1  # für Tests
number_modules_value = 30  # für Tests

def replace_degree(degree_text):
    if 'B.Sc.' in degree_text:
        return 'Bachelor of Science', 180, 1
    elif 'M.Sc.' in degree_text:
        return 'Master of Science', 120, 0
    else:
        return 'None', 1, 1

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

                        # Hier werden nur die gewünschten Spalten eingefügt
                        degree, etc_total, bachelor_flag = replace_degree(text)

                        insert_query = '''
                            INSERT INTO Course_of_study (
                                course_of_study_id, university_id, name, degree,
                                etc_total, number_modules, bachelor_flag
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        '''
                        # Beispielwerte für das Einfügen in die Spalten
                        cursor.execute(insert_query, (
                            value, university_id, text, degree,
                            etc_total, number_modules_value, bachelor_flag
                        ))

                        print(f"Eingefügt: ID: {value}, Studiengang: {text}")

            # Transaktion bestätigen und Verbindung schließen
            conn.commit()
            conn.close()

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
