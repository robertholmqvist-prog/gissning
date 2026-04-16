import random
import json

def meny():
    print("Välkommen till gissningsspelet!")
    print("1. Spela")
    print("2. Visa highscore")
    print("3. Avsluta")
    val = input("Välj ett alternativ: ")
    if val == "1":
        antal = spela()
        namn = input("Ange ditt namn för highscore: ")
        spar = [{"namn": namn, "gissningar": antal]
        spara_highscore(spar)
    elif val == "2":
        print("2")
    else:
        print("Avslutar spelet. Tack för att du spelade!")
    

def spela():
    siffra = random.randint(1, 10)
    antal_gissningar = 0
    while True:
        antal_gissningar += 1
        gissning = int(input("Gissa en siffra mellan 1 och 10: "))
        if gissning > siffra:
            print("Du gissa för högt!")
        elif gissning < siffra:
            print("Du gissa för lågt!")
        else:
            print(f"Grattis! Du gissade rätt! Antal gissningar: {antal_gissningar}")
            break
    return antal_gissningar

def spara_highscore(highscore_lista, filnamn="highscore.json"):
    with open(filnamn, "w", encoding="utf-8") as f:
        json.dump(highscore_lista, f, indent=4, ensure_ascii=False)

meny()