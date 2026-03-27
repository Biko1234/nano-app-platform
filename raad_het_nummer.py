import random


# Genereer een willekeurig getal op basis van de moeilijkheidsgraad
def genereer_getal(moeilijkheid):
    if moeilijkheid == 1:
        getal = random.randint(1, 10)
    elif moeilijkheid == 2:
        getal = random.randint(1, 50)
    else:
        getal = random.randint(1, 100)
    return getal


# Geeft het maximaal aantal pogingen terug op basis van moeilijkheid
def max_pogingen(moeilijkheid):
    if moeilijkheid == 1:
        return 5
    elif moeilijkheid == 2:
        return 7
    else:
        return 10


# Bereken de score op basis van moeilijkheidsgraad en aantal gebruikte pogingen
def score(moeilijkheidsgraad, aantal_pogingen):
    max_pog = max_pogingen(moeilijkheidsgraad)
    resultaat = (max_pog - aantal_pogingen) * moeilijkheidsgraad
    return resultaat


# Geef advies over de moeilijkheidsgraad op basis van de score
def advies_moeilijkheidsgraad(score_waarde):
    if score_waarde < 5:
        return "Probeer een lagere moeilijkheidsgraad."
    elif score_waarde <= 12:
        return "Goed bezig! Houd deze moeilijkheidsgraad aan."
    else:
        return "Je kunt een hogere moeilijkheidsgraad aan!"


# Hoofdfunctie voor het spel Raad het Nummer
def raad_het_nummer():
    print("--- Raad het nummer ---")
    print("")

    # Vraag de naam van de speler
    naam = input("Wat is je naam? ")
    if naam == "":
        print("Bye!")
        return

    print("Welkom, " + naam + "!")
    print("")

    # Vraag de moeilijkheidsgraad
    while True:
        keuze = input("Kies een moeilijkheid (1=makkelijk, 2=normaal, 3=moeilijk): ")
        if keuze == "":
            print("Bye!")
            return
        if keuze == "1" or keuze == "2" or keuze == "3":
            moeilijkheid = int(keuze)
            break
        else:
            print("Ongeldige keuze. Kies 1, 2 of 3.")

    # Genereer het getal en stel het max aantal pogingen in
    geheim_getal = genereer_getal(moeilijkheid)
    max_pog = max_pogingen(moeilijkheid)
    pogingen_gebruikt = 0

    print("")
    print("Je hebt nog " + str(max_pog) + " pogingen.")
    huidige_score = score(moeilijkheid, pogingen_gebruikt)
    print("Je huidige score is: " + str(huidige_score))

    # Laat de gebruiker raden
    gevonden = False
    while pogingen_gebruikt < max_pog:
        gok = input("Doe een gok (of enter om te stoppen): ")

        # Stop bij lege invoer
        if gok == "":
            print("Bye!")
            return

        # Controleer of de invoer een geldig getal is
        try:
            gok_getal = int(gok)
        except ValueError:
            print("Voer een geldig getal in.")
            continue
        pogingen_gebruikt = pogingen_gebruikt + 1

        # Controleer de gok
        if gok_getal == geheim_getal:
            print("Gevonden!")
            gevonden = True
            break
        elif abs(gok_getal - geheim_getal) <= 2:
            print("Dichtbij!")
        elif gok_getal < geheim_getal:
            print("Hoger!")
        else:
            print("Lager!")

        # Toon resterende pogingen en score
        resterende_pogingen = max_pog - pogingen_gebruikt
        print("Je hebt nog " + str(resterende_pogingen) + " pogingen.")
        huidige_score = score(moeilijkheid, pogingen_gebruikt)
        print("Je huidige score is: " + str(huidige_score))

    # Einde van het spel
    print("")
    eind_score = score(moeilijkheid, pogingen_gebruikt)

    if gevonden:
        print("Je score deze sessie: " + str(eind_score))
        print("Advies: " + advies_moeilijkheidsgraad(eind_score))
    else:
        print("Jammer, je hebt het niet kunnen raden, het juiste getal was " + str(geheim_getal))
        print("Je score deze sessie: 0")
        print("Advies: " + advies_moeilijkheidsgraad(0))

    print("Bye!")


# Start het spel als dit bestand direct wordt uitgevoerd
if __name__ == "__main__":
    raad_het_nummer()
