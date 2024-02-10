# script to retrieve the JSON data of the course of study
import requests

# Basic URL for retrieving the data
base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

# List of different values for the parameter "degree program"
studiengang_list = [1]  # Here you can add the different modules of study programs
for studiengang in studiengang_list:
    try:
        # Create current URL with the current degree program
        current_url = base_url.format(studiengang=studiengang)
        
        # Retrieve JSON data from the current URL
        response = requests.get(current_url)

        # Check whether the request was successful (status code 200) Retrieve JSON data from the current URL
        if response.status_code == 200:
            # Extract JSON data from the response
            json_data = response.json()

            # If the data is returned in the form of a list
            if isinstance(json_data, list):
                for entry in json_data:
                    if 'value' in entry and 'text' in entry:
                        value = entry['value']
                        text = entry['text']
                        print(f"ID: {value}, Studiengang: {text}")
                    else:
                        print("Keine 'value' und 'text'-Daten gefunden in einem Eintrag der Liste")
            # If the data is not returned as a list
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
