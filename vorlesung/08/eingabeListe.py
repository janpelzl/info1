woerter = []

wort = " "
while wort != ("ende"):
    wort = input("Bitte Wort eingeben: ")
    woerter.append(wort)

woerter.pop()

print(f"Die Liste enthält {len(woerter)} Elemente: ")
print(woerter)