import random

geheimzahl = random.randint(1, 20)
tipp = int(input("Rate (1-20):"))



print(geheimzahl)

if tipp == geheimzahl:
    print("Richtig! Gewonnen!")
elif tipp < geheimzahl:
    print("Zu tief!")
else:
    print("Zu hoch!")

