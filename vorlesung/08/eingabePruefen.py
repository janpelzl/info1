# Berechnung einer Quadratzahl

# Nutze while-Schleife, um Nutzereingabe auf Gültigkeit zu prüfen
zahl = "keineZahl"
while not zahl.isnumeric():
    zahl = input("Gib Zahl ein: ")

zahl = int(zahl)

quadrat = zahl**2
print(f"Das Quadrat der Zahl {zahl} ist {quadrat}")