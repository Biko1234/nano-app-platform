import requests
from raad_het_nummer import raad_het_nummer
from galgje import galgje


# Haal een willekeurige grap op via de Joke API
def haal_grap_op():
    print("")
    print("--- Random Grap ---")
    print("")
    try:
        url = "https://v2.jokeapi.dev/joke/Any?lang=en&type=twopart"
        antwoord = requests.get(url)
        data = antwoord.json()

        if data["type"] == "twopart":
            print(data["setup"])
            invoer = input("(Druk enter voor het antwoord...)")
            print(data["delivery"])
        else:
            print(data["joke"])
    except:
        print("Kon geen grap ophalen. Controleer je internetverbinding.")

    print("")


# Toon het hoofdmenu van het platform
def toon_menu():
    print("")
    print("========================================")
    print("   Welkom bij het Nano App Platform!")
    print("========================================")
    print("")
    print("Kies een app:")
    print("1. Raad het Nummer")
    print("2. Galgje")
    print("3. Random Grap (via API)")
    print("4. Stoppen")
    print("")


# Hoofdfunctie van het platform
def main():
    while True:
        toon_menu()
        keuze = input("Jouw keuze: ")

        if keuze == "1":
            raad_het_nummer()
        elif keuze == "2":
            galgje()
        elif keuze == "3":
            haal_grap_op()
        elif keuze == "4":
            print("")
            print("Bedankt voor het gebruiken van het Nano App Platform!")
            print("Tot de volgende keer!")
            break
        else:
            print("Ongeldige keuze. Kies een optie van 1 tot 4.")


# Start het platform
if __name__ == "__main__":
    main()
