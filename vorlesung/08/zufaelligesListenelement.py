# Zufällige Auswahl eines Elementes aus einer Liste
import random

namen = ["Alice", "Bob", "Charlie", "Dave", "Eric"]

# umständlich (aber korrekt)
listenlaenge = len(namen)
zufaelligerIndex = random.randint(0,listenlaenge-1)
print(f"Die Wahl trifft auf {namen[zufaelligerIndex]}")

# oder VIEL EINFACHER
print(f"Die 2. Wahl trifft auf {random.choice(namen)}")