import requests
import json

# Die URL, von der Sie JSON-Daten abrufen möchten
url = "https://www.thm.de/organizer/de/?option=com_organizer&view=ProgramOptions&format=json&organizationID=14"

try:
    # JSON-Daten von der URL abrufen
    response = requests.get(url)

    # Überprüfen, ob die Anfrage erfolgreich war (Statuscode 200)
    if response.status_code == 200:
        # JSON-Daten aus der Antwort extrahieren
        json_data = response.json()

        # JSON-Daten auf der Konsole ausgeben
        print(json.dumps(json_data, indent=4))  # Pretty Print für bessere Lesbarkeit

    else:
        print(f"Fehler beim Abrufen der Daten. Statuscode: {response.status_code}")

except Exception as e:
    print(f"Fehler beim Abrufen der Daten: {str(e)}")
