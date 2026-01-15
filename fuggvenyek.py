import random

def kod_generalas():
    blokk = {}
    szinek = ['p', 'k', 'z', 's', 'n', 'l']
    i = 1
    while i <= 4:
        akt_szin = random.choice(szinek)
        blokk[f'{i}'] = akt_szin
        i += 1
    return blokk

def tippeles():
    tipp = []
    i = 0
    print("Piros, Kék, Zöld, Sárga, Narancs, Lila")
    print("(Tippeléshez az adott szín kezdőbetüjét kell megadni)")
    while i < 4:
        tippelt = str(input("Tippelj: "))
        tipp.append(tippelt.lower())
        i += 1
    return tipp

def ellenorzes(tipp, blokk):
    ellenorzo = [0, 0, 0, 0]
    for kulcs in blokk:
        i = 0
        while i < len(blokk):
            if tipp[int(kulcs)-1] == blokk[str(i + 1)]:
                ellenorzo[int(kulcs)-1] = 1
            i += 1
        if tipp[int(kulcs)-1] == blokk[kulcs]:
            ellenorzo[int(kulcs)-1] = 2
    return ellenorzo

def visszajelzes(ellenorzo):
    talalt = 0
    melle = 0
    nincs = 0
    i = 0
    while i < len(ellenorzo):
        if ellenorzo[i] == 0:
            nincs += 1
        elif ellenorzo[i] == 1:
            melle += 1
        elif ellenorzo[i] == 2:
            talalt += 1
        i += 1
    if talalt != 0:
        print(f"{talalt} db találatod lett")
    if melle != 0:
        print(f"{melle} db színt eltaláltál, de rossz helyen van")
    if nincs != 0:
        print(f"{nincs} nem talált")

def vege(ellenorzo):
    vegevan = False
    if ellenorzo[0] == 2 and ellenorzo[1] == 2 and ellenorzo[2] == 2 and ellenorzo[3] == 2:
        vegevan = True
    return vegevan