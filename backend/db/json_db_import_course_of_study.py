import requests
import sqlite3

base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"
university_id = 1
number_modules_value = 30

def replace_degree(degree_text):
    if 'B.Sc.' in degree_text:
        return 'Bachelor of Science', 180, 1
    elif 'M.Sc.' in degree_text:
        return 'Master of Science', 120, 0
    elif 'M.A.' in degree_text:
        return 'Master of Science', 120, 0
    else:
        return 'None', 1, 1

studiengang_list = [1]

for studiengang in studiengang_list:
    try:
        current_url = base_url.format(studiengang=studiengang)
        response = requests.get(current_url)

        if response.status_code == 200:
            json_data = response.json()

            for entry in json_data:
                if 'value' in entry and 'text' in entry:
                    value = entry['value']
                    text = entry['text']

                    if text in ['Diverse FB MNI Veranstaltungen', 'FB MNI Klausuren']:
                        print(f"Löschen des Eintrags '{text}' aus der Tabelle 'Course_of_study'...")
                        conn = sqlite3.connect('Studytrackr.db')
                        cursor = conn.cursor()

                        delete_query = '''
                            DELETE FROM Course_of_study WHERE name = ?
                        '''
                        cursor.execute(delete_query, (text,))
                        conn.commit()
                        conn.close()
                    else:
                        degree, etc_total, bachelor_flag = replace_degree(text)

                        conn = sqlite3.connect('Studytrackr.db')
                        cursor = conn.cursor()

                        insert_query = '''
                            INSERT INTO Course_of_study (
                                course_of_study_id, university_id, name, degree,
                                etc_total, number_modules, bachelor_flag
                            )
                            VALUES (?, ?, ?, ?, ?, ?, ?)
                        '''

                        cursor.execute(insert_query, (
                            value, university_id, text, degree,
                            etc_total, number_modules_value, bachelor_flag
                        ))

                        print(f"Eingefügt: ID: {value}, Studiengang: {text}")

                        conn.commit()
                        conn.close()

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
