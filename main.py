import fuggvenyek

cv = 2
blokk = fuggvenyek.kod_generalas()
print(f"1. kör (1/9)")
tipp = fuggvenyek.tippeles()
ellenorzo = fuggvenyek.ellenorzes(tipp, blokk)
fuggvenyek.visszajelzes(ellenorzo)

while not(fuggvenyek.vege(ellenorzo)) and cv <= 9:
    print(f"{cv}. kör ({cv}/9)")
    if cv == 9:
        print("Utolsó esély!")
    tipp = fuggvenyek.tippeles()
    ellenorzo = fuggvenyek.ellenorzes(tipp, blokk)
    fuggvenyek.visszajelzes(ellenorzo)
    cv += 1
if fuggvenyek.vege(ellenorzo):
    print("Gratulálok megnyerted a játékot!")
else:
    print("Vesztettél!")

