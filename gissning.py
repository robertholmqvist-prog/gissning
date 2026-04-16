import random
import json

def meny():
    print("Välkommen till gissningsspelet!")
    while True:
        print("1. Spela")
        print("2. Visa highscore")
        print("3. Avsluta")
        val = input("Välj ett alternativ: ")
        if val == "1":
            nivå = input("Välj svårighetsgrad (lätt, medel, svår): ")
            if nivå == "lätt":
                level = 10
            elif nivå == "medel":
                level = 100
            elif nivå == "svår":¨
                level = 1000
            else:
                print("Ogiltig svårighetsgrad. Vänligen välj lätt, medel eller svår.")
                continue
            antal = spela(level)
            namn = input("Ange ditt namn för highscore: ")
            spar = {"namn": namn, "gissningar": antal}
            spara_highscore(spar)
            continue
        elif val == "2":
            visa_highscore()
            continue
        elif val == "3":
            print("Avslutar spelet. Tack för att du spelade!")
            break
        else:
            print("Ogiltigt val. Vänligen välj 1, 2 eller 3.")

    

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
        elif gissning == siffra:
            print(f"Grattis! Du gissade rätt! Antal gissningar: {antal_gissningar}")
            break
        else:
            print("Ogiltig gissning. Vänligen gissa en siffra mellan 1 och 10.")
    return antal_gissningar

def spara_highscore(score, filnamn="highscore.json"):
    try:
        with open(filnamn, "r", encoding="utf-8") as f:
            highscore_lista = json.load(f)
    except FileNotFoundError:
        highscore_lista = []
        
    highscore_lista.append(score)
    with open(filnamn, "w", encoding="utf-8") as f:
        json.dump(highscore_lista, f, indent=4, ensure_ascii=False)

def visa_highscore(filnamn="highscore.json"):
    try:
        with open(filnamn, "r", encoding="utf-8") as f:
            highscore_lista = json.load(f)
        highscore_lista = sorted(highscore_lista, key=lambda x: x["gissningar"])
        print("Highscore:")
        for i in highscore_lista:
            print(f"{i['namn']}: {i['gissningar']} gissningar")
    except FileNotFoundError:
        print("Ingen highscore än så länge.")



meny()