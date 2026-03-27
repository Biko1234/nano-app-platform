import random


# Lees alle woorden uit het bestand en maak er een dictionary van met moeilijkheidsgraad
def lees_woorden(bestandsnaam):
    woorden_dict = {}
    try:
        bestand = open(bestandsnaam, "r")
        regels = bestand.readlines()
        bestand.close()
    except FileNotFoundError:
        print("Fout: het bestand '" + bestandsnaam + "' is niet gevonden.")
        return woorden_dict

    for regel in regels:
        woord = regel.strip()
        if woord == "":
            continue
        # Bepaal moeilijkheidsgraad op basis van woordlengte
        if len(woord) < 6:
            moeilijkheid = 1
        elif len(woord) <= 11:
            moeilijkheid = 2
        else:
            moeilijkheid = 3
        woorden_dict[woord] = moeilijkheid

    return woorden_dict


# Schrijf de woordenlijst terug naar het bestand
def sla_woorden_op(bestandsnaam, woorden_dict):
    try:
        bestand = open(bestandsnaam, "w")
        for woord in woorden_dict:
            bestand.write(woord + "\n")
        bestand.close()
    except:
        print("Fout: kon niet schrijven naar '" + bestandsnaam + "'.")


# Bereken de score
def bereken_score(aantal_levens_over, moeilijkheid):
    return aantal_levens_over * moeilijkheid


# Voeg de score toe aan het scorebestand
def voeg_score_toe(naam, woord, score_waarde):
    try:
        bestand = open("scores.txt", "a")
        bestand.write(naam + "," + woord + "," + str(score_waarde) + "\n")
        bestand.close()
    except:
        print("Fout: kon score niet opslaan.")


# Toon de tussenstand van het woord met geraden letters
def toon_tussenstand(woord, geraden_letters):
    resultaat = ""
    for letter in woord:
        if letter in geraden_letters:
            resultaat = resultaat + letter.upper() + " "
        else:
            resultaat = resultaat + "_ "
    resultaat = resultaat.strip()
    return resultaat


# Kies een willekeurig woord met de meegegeven moeilijkheidsgraad
def kies_woord(woorden_dict, moeilijkheidsgraad):
    mogelijke_woorden = []
    for woord in woorden_dict:
        if woorden_dict[woord] == moeilijkheidsgraad:
            mogelijke_woorden.append(woord)

    if len(mogelijke_woorden) == 0:
        return None

    gekozen = random.choice(mogelijke_woorden)
    return gekozen


# Bepaal het aantal levens op basis van moeilijkheidsgraad
def bepaal_levens(moeilijkheid):
    if moeilijkheid == 1:
        return 10
    elif moeilijkheid == 2:
        return 8
    else:
        return 6


# Controleer of het woord volledig geraden is
def is_woord_geraden(woord, geraden_letters):
    for letter in woord:
        if letter not in geraden_letters:
            return False
    return True


# Speel een sessie galgje
def speel_sessie(woorden_dict):
    print("")
    naam = input("Je naam: ")
    if naam == "":
        print("Sessie afgebroken.")
        return

    # Vraag moeilijkheidsgraad
    while True:
        keuze = input("Kies een moeilijkheid (1=makkelijk, 2=normaal, 3=moeilijk): ")
        if keuze == "":
            print("Sessie afgebroken.")
            return
        if keuze == "1" or keuze == "2" or keuze == "3":
            moeilijkheid = int(keuze)
            break
        else:
            print("Ongeldige keuze. Kies 1, 2 of 3.")

    # Kies een woord
    woord = kies_woord(woorden_dict, moeilijkheid)
    if woord is None:
        print("Geen woorden beschikbaar voor deze moeilijkheidsgraad.")
        return

    levens = bepaal_levens(moeilijkheid)
    geraden_letters = []
    foutieve_letters = []
    pogingen = 0

    print("")
    tussenstand = toon_tussenstand(woord, geraden_letters)
    print("Woord gekozen (moeilijk " + str(moeilijkheid) + "): " + tussenstand + " (lengte " + str(len(woord)) + ", levens: " + str(levens) + ")")

    # Raadlus
    while levens > 0:
        invoer = input("Raad een letter (Enter om te stoppen): ")

        # Stop bij lege invoer
        if invoer == "":
            print("Sessie afgebroken.")
            return

        # Controleer of het een enkele letter is
        if len(invoer) != 1 or not invoer.isalpha():
            print("Voer een enkele letter in.")
            continue

        letter = invoer.lower()
        pogingen = pogingen + 1

        # Controleer of de letter al geraden is
        if letter in geraden_letters or letter in foutieve_letters:
            print("Deze letter heb je al geraden!")
            pogingen = pogingen - 1
            continue

        # Controleer of de letter in het woord zit
        if letter in woord:
            geraden_letters.append(letter)
            tussenstand = toon_tussenstand(woord, geraden_letters)
            print("Goed! " + tussenstand)

            # Controleer of het woord volledig geraden is
            if is_woord_geraden(woord, geraden_letters):
                print("")
                print("--- Sessie resultaat ---")
                score_waarde = bereken_score(levens, moeilijkheid)
                print("Woord: " + woord + " | Resultaat: WIN")
                print("Pogingen: " + str(pogingen) + " | Levens resterend: " + str(levens))
                print("Score: " + str(score_waarde))
                voeg_score_toe(naam, woord, score_waarde)
                return
        else:
            foutieve_letters.append(letter)
            levens = levens - 1
            tussenstand = toon_tussenstand(woord, geraden_letters)
            print("Mis! " + tussenstand + " (levens: " + str(levens) + ")")

        # Toon foutieve letters
        if len(foutieve_letters) > 0:
            fouten_tekst = ""
            for f in foutieve_letters:
                fouten_tekst = fouten_tekst + f + " "
            print("Foutieve letters: " + fouten_tekst.strip())

    # Niet geraden
    print("")
    print("--- Sessie resultaat ---")
    print("Woord: " + woord + " | Resultaat: VERLOREN")
    print("Het woord was: " + woord.upper())
    print("Score: 0")
    voeg_score_toe(naam, woord, 0)


# Voeg een woord toe aan de woordenlijst
def voeg_woord_toe(woorden_dict, bestandsnaam):
    nieuw_woord = input("Voer het nieuwe woord in: ")
    if nieuw_woord == "":
        print("Geen woord ingevoerd.")
        return woorden_dict

    nieuw_woord = nieuw_woord.lower().strip()

    if nieuw_woord in woorden_dict:
        print("Dit woord staat al in de woordenlijst.")
        return woorden_dict

    # Bepaal moeilijkheid
    if len(nieuw_woord) < 6:
        moeilijkheid = 1
    elif len(nieuw_woord) <= 11:
        moeilijkheid = 2
    else:
        moeilijkheid = 3

    woorden_dict[nieuw_woord] = moeilijkheid
    sla_woorden_op(bestandsnaam, woorden_dict)
    print("'" + nieuw_woord + "' is toegevoegd (moeilijkheid: " + str(moeilijkheid) + ").")
    return woorden_dict


# Verwijder een woord uit de woordenlijst
def verwijder_woord(woorden_dict, bestandsnaam):
    woord = input("Welk woord wil je verwijderen? ")
    if woord == "":
        print("Geen woord ingevoerd.")
        return woorden_dict

    woord = woord.lower().strip()

    if woord not in woorden_dict:
        print("Dit woord staat niet in de woordenlijst.")
        return woorden_dict

    del woorden_dict[woord]
    sla_woorden_op(bestandsnaam, woorden_dict)
    print("'" + woord + "' is verwijderd uit de woordenlijst.")
    return woorden_dict


# Hoofdfunctie met menu voor Galgje
def galgje():
    bestandsnaam = "woorden.txt"
    woorden_dict = lees_woorden(bestandsnaam)

    while True:
        print("")
        print("=== Galgje Controller ===")
        print("")
        print("Kies een optie:")
        print("1. Speel galgje")
        print("2. Verwijder een woord uit de woordenlijst")
        print("3. Voeg woord toe aan de woordenlijst")
        print("4. Toon aantal woorden in de woordenlijst")
        print("5. Stoppen")

        keuze = input(">> ")

        if keuze == "1":
            speel_sessie(woorden_dict)
        elif keuze == "2":
            woorden_dict = verwijder_woord(woorden_dict, bestandsnaam)
        elif keuze == "3":
            woorden_dict = voeg_woord_toe(woorden_dict, bestandsnaam)
        elif keuze == "4":
            print("Aantal woorden in woordenbestand: " + str(len(woorden_dict)))
        elif keuze == "5":
            print("Tot de volgende keer!")
            print("bye")
            break
        else:
            print("Ongeldige keuze. Kies een optie van 1 tot 5.")


# Start galgje als dit bestand direct wordt uitgevoerd
if __name__ == "__main__":
    galgje()
