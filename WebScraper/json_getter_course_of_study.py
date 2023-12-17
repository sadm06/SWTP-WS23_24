import requests

# Basis-URL für den Abruf der Daten
base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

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

            # Wenn die Daten in Form einer Liste zurückkommen
            if isinstance(json_data, list):
                for entry in json_data:
                    if 'value' in entry and 'text' in entry:
                        value = entry['value']
                        text = entry['text']
                        print(f"ID: {value}, Studiengang: {text}")
                    else:
                        print("Keine 'value' und 'text'-Daten gefunden in einem Eintrag der Liste")
            # Wenn die Daten nicht als Liste zurückkommen
            elif 'value' in json_data and 'text' in json_data:
                value = json_data['value']
                text = json_data['text']
                print(f"ID: {value}, Studiengang: {text}")
            else:
                print("Keine 'value' und 'text'-Daten gefunden")

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
