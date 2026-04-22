
import csv
import os

SCRIPT_ORDNER = os.path.dirname(os.path.abspath(__file__))
DATEI_NAME = os.path.join(SCRIPT_ORDNER, "beobachtungen_neu.csv")


def zeige_beobachtung(zeile):
    print("Tiergruppe:", zeile[0])
    print("Art:", zeile[1])
    print("Lateinischer Name:", zeile[2])
    print("Ort:", zeile[3])
    print("Habitat:", zeile[4])
    print("Datum:", zeile[5])
    print("Kontext:", zeile[6])
    print("------------------------")
    
def datei_pruefen():
    if not os.path.exists(DATEI_NAME) or os.path.getsize(DATEI_NAME) == 0:
        print("Noch keine Beobachtungen gespeichert.")
        return False
    return True

def alle_beobachtungen_anzeigen():
    if not datei_pruefen():
        return

    with open(DATEI_NAME, "r", encoding="utf-8") as datei:
        reader = csv.reader(datei, delimiter=";")
        next(reader, None)

        print("Gespeicherte Beobachtungen:")
        for zeile in reader:
            zeige_beobachtung(zeile)

def neue_beobachtung_eingeben():
    print("Hallo fellow birder")
    print("Welches Tier hast du gesichtet?")
    print("1 = Vogel")
    print("2 = Säugetier")
    print("3 = Reptil")
    print("4 = Insekt")
    print("5 = Amphibie")

    auswahl = input("Bitte Zahl eingeben: ")
    tiergruppe = ""

    if auswahl == "1":
        tiergruppe = "Aves"
        print("Du hast Vogel gewählt.")
    elif auswahl == "2":
        tiergruppe = "Mammalia"
        print("Du hast Säugetier gewählt.")
    elif auswahl == "3":
        tiergruppe = "Reptilia"
        print("Du hast Reptil gewählt.")
    elif auswahl == "4":
        tiergruppe = "Insecta"
        print("Du hast Insekt gewählt.")
    elif auswahl == "5":
        tiergruppe = "Amphibia"
        print("Du hast Amphibie gewählt.")
    else:
        print("Ungültige Eingabe.")
        return

    if tiergruppe == "Aves":
        common_name = input("Welchen Vogel hast du gesehen? ")
        lateinischer_name = input("Kennst du den lateinischen Namen? (kann leer bleiben): ")
        ort = input("Wo hast du den Vogel gesichtet? (Ort, Stadt, Land): ")

        print("In welchem Habitat war das?")
        print("1 = Wald")
        print("2 = Wiese")
        print("3 = Gewässer")
        print("4 = Stadt")
        print("5 = Sonstiges")

        habitat_wahl = input("Bitte Zahl eingeben: ")

        if habitat_wahl == "1":
            habitat = "Wald"
        elif habitat_wahl == "2":
            habitat = "Wiese"
        elif habitat_wahl == "3":
            habitat = "Gewässer"
        elif habitat_wahl == "4":
            habitat = "Stadt"
        elif habitat_wahl == "5":
            habitat = "Sonstiges"
        else:
            habitat = "Unbekannt"

        datum = input("Wann hast du den Vogel gesichtet? (Datum): ")

        print("In welchem Kontext hast du das Tier gesehen?")
        print("1 = Nahrungssuche")
        print("2 = Paarung")
        print("3 = Nestbau")
        print("4 = Brutpflege")
        print("5 = Flug / Bewegung")

        kontext_wahl = input("Bitte Zahl eingeben: ")

        if kontext_wahl == "1":
            kontext = "Nahrungssuche"
        elif kontext_wahl == "2":
            kontext = "Paarung"
        elif kontext_wahl == "3":
            kontext = "Nestbau"
        elif kontext_wahl == "4":
            kontext = "Brutpflege"
        elif kontext_wahl == "5":
            kontext = "Bewegung"
        else:
            kontext = "Unbekannt"

        print("Danke, deine Beobachtung wurde erfasst:")
        print("Tiergruppe:", tiergruppe)
        print("Art:", common_name)
        print("Lateinischer Name:", lateinischer_name)
        print("Ort:", ort)
        print("Habitat:", habitat)
        print("Datum:", datum)
        print("Kontext:", kontext)

        datei_existiert = os.path.exists(DATEI_NAME)
        datei_ist_leer = not datei_existiert or os.path.getsize(DATEI_NAME) == 0

        with open(DATEI_NAME, "a", newline="", encoding="utf-8") as datei:
            writer = csv.writer(datei, delimiter=";")

            if datei_ist_leer:
                writer.writerow(["Tiergruppe", "Art", "Lateinischer Name", "Ort", "Habitat", "Datum", "Kontext"])

            writer.writerow([tiergruppe, common_name, lateinischer_name, ort, habitat, datum, kontext])

    else:
        print("Sorry! Diese Tiergruppe ist in Version 1 noch nicht umgesetzt. Wir arbeiten dran :)")

def nach_art_filtern():
    if not datei_pruefen():
        return

    suchart = input("Nach welcher Art möchtest du suchen? ")

    with open(DATEI_NAME, "r", encoding="utf-8") as datei:
        reader = csv.reader(datei, delimiter=";")
        next(reader, None)

        print("Gefundene Beobachtungen:")
        gefunden = False

        for zeile in reader:
            if suchart.lower() in zeile[1].lower():
                gefunden = True
                zeige_beobachtung(zeile)

        if not gefunden:
            print("Keine Beobachtung gefunden.")


def nach_ort_filtern():
    if not datei_pruefen():
        return

    suchort = input("In welchem Ort möchtest du suchen? ")

    with open(DATEI_NAME, "r", encoding="utf-8") as datei:
        reader = csv.reader(datei, delimiter=";")
        next(reader, None)

        print("Gefundene Beobachtungen:")
        gefunden = False

        for zeile in reader:
            if suchort.lower() in zeile[3].lower():
                gefunden = True
                zeige_beobachtung(zeile)

        if not gefunden:
            print("Keine Beobachtung gefunden.")


def nach_ort_und_art_filtern():
    if not datei_pruefen():
        return

    suchart = input("Nach welcher Art möchtest du suchen? ")
    suchort = input("In welchem Ort möchtest du suchen? ")

    with open(DATEI_NAME, "r", encoding="utf-8") as datei:
        reader = csv.reader(datei, delimiter=";")
        next(reader, None)

        print("Gefundene Beobachtungen:")
        gefunden = False

        for zeile in reader:
            if suchart.lower() in zeile[1].lower() and suchort.lower() in zeile[3].lower():
                gefunden = True
                zeige_beobachtung(zeile)

        if not gefunden:
            print("Keine Beobachtungen gefunden.")


print("1 = Neue Beobachtung eingeben")
print("2 = Alle Beobachtungen anzeigen")
print("3 = Nach Art filtern")
print("4 = Nach Ort filtern")
print("5 = Nach Ort und Art filtern")

menue = input("Bitte wählen: ")

if menue == "1":
    neue_beobachtung_eingeben()
elif menue == "2":
    alle_beobachtungen_anzeigen()
elif menue == "3":
    nach_art_filtern()
elif menue == "4":
    nach_ort_filtern()
elif menue == "5":
    nach_ort_und_art_filtern()
else:
    print("Ungültige Menü-Auswahl.")
