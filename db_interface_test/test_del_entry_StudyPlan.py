import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  # Passe den Pfad entsprechend an
sys.path.append(module_path)

from del_entry_StudyPlan import delete_from_studyplan

# Annahme: Eintrag mit der ID '123' soll gelöscht werden
studyPlan_id = '2'

# Aufruf der Funktion delete_from_studyplan mit der entsprechenden entry_id
delete_from_studyplan(studyPlan_id)
 