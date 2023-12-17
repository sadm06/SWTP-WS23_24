import requests
import json

# Basis-URL für den Abruf der Daten
base_url = "https://www.thm.de/organizer/de/?option=com_organizer&view=Subjects&programID={studiengang}&format=json&organizationID=14"

#base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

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

           
             # Filtern von name und id für alle Einträge in der Response
        for entry_key, entry_value in json_data.items():
            name = entry_value.get('name')
            module_id = entry_value.get('id')

            if name and module_id:
                 print(f"ID: {module_id}, Name: {name}")

            # JSON-Daten auf der Konsole ausgeben
            print(f"JSON-Daten für Studiengang {studiengang}:")
            print(json.dumps(json_data, indent=4))  # Pretty Print für bessere Lesbarkeit

        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
