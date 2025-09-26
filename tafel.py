import random

def tafel_quiz():
    print("Welkom bij de tafels quiz! Geef het juiste antwoord om verder te gaan.")
    while True:
        # Genereer twee willekeurige getallen
        getal1 = random.randint(1, 10)
        getal2 = random.randint(1, 10)
        
        # Bereken het juiste antwoord
        juist_antwoord = getal1 * getal2
        
        # Vraag de gebruiker om het antwoord
        while True:
            try:
                antwoord = int(input(f"Wat is {getal1} x {getal2}? "))
                if antwoord == juist_antwoord:
                    print("Goed gedaan! Laten we doorgaan naar de volgende.")
                    break  # Ga naar de volgende tafel
                else:
                    print("Fout antwoord. Probeer het opnieuw.")
            except ValueError:
                print("Ongeldige invoer. Voer een getal in.")
                
# Start het programma
tafel_quiz()