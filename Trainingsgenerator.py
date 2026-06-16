import csv
import os
from datetime import date

os.chdir(os.path.dirname(os.path.abspath(__file__)))

# --- Eingabe ---
while True:
    tage_input = input("Trainingstage mit Komma (z.B. Mo,Mi,Fr): ")
    tage = tage_input.split(",")

    ziel = input("Trainingsziel (Ausdauer / Kraft): ")
    level_input = input("Fitnesslevel (1-5): ")

    if not level_input.isdigit():
        print("Fehler: Fitnesslevel muss eine Zahl sein!")
        continue

    level = int(level_input)

    if level < 1 or level > 5:
        print("Fehler: Fitnesslevel muss zwischen 1 und 5 liegen!")
        continue

    if ziel not in ["Ausdauer", "Kraft"]:
        print("Fehler: Ziel muss genau 'Ausdauer' oder 'Kraft' sein!")
        continue

    print("Eingaben akzeptiert!")
    break