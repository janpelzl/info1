import turtle

meineKroeten = []

for anzahl in range(10):
    eineKroete = turtle.Turtle()
    eineKroete.left(anzahl*10)
    eineKroete.forward(anzahl*10)
    meineKroeten.append(eineKroete)

meineKroeten[4].forward(100)

turtle.exitonclick()
