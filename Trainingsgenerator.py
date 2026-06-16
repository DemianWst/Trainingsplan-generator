import csv
import os
from datetime import date

os.chdir(os.path.dirname(os.path.abspath(__file__)))



befehl = input("Tippe 'delete all' um CSV zu löschen, oder Enter zum Weitermachen: ")
if befehl == "delete all":
    if os.path.exists("trainingsplan.csv"):
        open("trainingsplan.csv", "w").close()
        print("CSV wurde geleert!")
    else:
        print("Keine CSV gefunden.")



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

anzahl_tage = len(tage)

# --- Kraft-Übungen je nach Tagesanzahl ---
if anzahl_tage <= 2:
    kraft_übungen = ["Squats → 4x10", "Liegestütze → 3x12", "Plank → 3x45sek", "Dips → 3x10"]
elif anzahl_tage <= 4:
    kraft_übungen = ["Push: Liegestütze → 4x12, Dips → 4x10", "Pull: Klimmzüge → 3x8, Rudern → 4x10", "Legs: Squats → 4x10, Ausfallschritte → 3x12"]
else:
    kraft_übungen = ["Brust & Trizeps: Liegestütze → 5x15", "Rücken & Bizeps: Klimmzüge → 4x10", "Beine: Squats → 5x10"]

# --- Übungen Dictionary ---
übungen = {
    "Kraft": kraft_übungen,
    "Ausdauer": [
        "Laufen → 30 min, lockeres Tempo",
        "Intervalltraining → 8x 1 min Sprint, 1 min Pause",
        "Sprints → 10x 30m Vollsprint, 90 sek Pause",
        "Seilspringen → 5x 3 min, 1 min Pause"
    ]
}

# --- Intensität ---
if ziel == "Kraft":
    if level <= 2:
        intensität = "leicht → 3 Sätze, 10 Wdh."
    elif level <= 4:
        intensität = "mittel → 4 Sätze, 12 Wdh."
    else:
        intensität = "intensiv → 5 Sätze, 15 Wdh."

elif ziel == "Ausdauer":
    if level <= 2:
        intensität = "leicht → 20 min, lockeres Tempo"
    elif level <= 4:
        intensität = "mittel → 35 min, flottes Tempo"
    else:
        intensität = "intensiv → 50 min, hohes Tempo"

# --- Ausgabe ---
def plan_ausgeben(tage, ziel, übungen, intensität):
    print("\n--- Dein Trainingsplan ---")
    print(f"Intensität: {intensität}")
    for i, tag in enumerate(tage):
        übung = übungen[ziel][i % len(übungen[ziel])]
        print(tag, "→", übung)

plan_ausgeben(tage, ziel, übungen, intensität)

# --- Woche berechnen ---
csv_datei = "trainingsplan.csv"

letzte_woche = 0
if os.path.exists(csv_datei):
    with open(csv_datei, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        try:
            next(reader)  # Header überspringen
        except StopIteration:
            pass
        for zeile in reader:
            if zeile:
                nummer = int(zeile[0].replace("Woche ", ""))
                if nummer > letzte_woche:
                    letzte_woche = nummer

aktuelle_woche = f"Woche {letzte_woche + 1}"

# --- CSV speichern ---
datei_neu = not os.path.exists(csv_datei)

with open(csv_datei, "a", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    if datei_neu:
        writer.writerow(["Woche", "Ziel", "Level", "Tag", "Übung"])
    for i, tag in enumerate(tage):
        übung = übungen[ziel][i % len(übungen[ziel])]
        writer.writerow([aktuelle_woche, ziel, level, tag, übung])

print(f"Plan gespeichert als {aktuelle_woche} in '{csv_datei}'")
