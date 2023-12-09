import sys
import os

# Pfadeinstellungen anpassen
module_path = os.path.abspath(os.path.join('..', 'db_interface'))  # Passe den Pfad entsprechend an
sys.path.append(module_path)

# Importiere die Funktion aus dem Modul
from ects_sum import get_ects_sum  # Benenne die Funktion um, um Überschreibungen zu vermeiden

# Definiere die Modulcodes
module_code1 = 'CS1013'
module_code2 = 'CS1014'

# Rufe die Funktion auf und erhalte die Summe der ECTS
total_ects = get_ects_sum(module_code1, module_code2)  # Verwende den importierten Funktionsnamen

# Ausgabe des Ergebnisses
if total_ects is not None:
    print(f"Gesamt-ECTS für {module_code1} und {module_code2}: {total_ects}")
else:
    print("Ein Fehler ist aufgetreten.")
