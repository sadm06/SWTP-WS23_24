# script to retrieve the JSON data of the modules
import requests
import json

# Basic URL for retrieving the data
base_url = "https://www.thm.de/organizer/de/?option=com_organizer&view=Subjects&programID={studiengang}&format=json&organizationID=14"

#base_url = "https://www.thm.de/organizer/?option=com_organizer&view=CategoryOptions&format=json&organizationID=14"

# List of different values for the parameter "degree program"
studiengang_list = [1]  # Here you can add the different modules of study programs
for studiengang in studiengang_list:
    try:
        # Create current URL with the current degree program
        current_url = base_url.format(studiengang=studiengang)
        
        # Retrieve JSON data from the current URL
        response = requests.get(current_url)

        # Check whether the request was successful (status code 200)
        if response.status_code == 200:
            # Extract JSON data from the response
            json_data = response.json()

             # Filter name and id for all entries in the response
        for entry_key, entry_value in json_data.items():
            name = entry_value.get('name')
            module_id = entry_value.get('id')

            if name and module_id:
                 print(f"ID: {module_id}, Name: {name}")

            # Output JSON data to the console
            print(f"JSON-Daten für Studiengang {studiengang}:")
            print(json.dumps(json_data, indent=4))  # Pretty Print for better readability
        else:
            print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}. Statuscode: {response.status_code}")

    except Exception as e:
        print(f"Fehler beim Abrufen der Daten für Studiengang {studiengang}: {str(e)}")
