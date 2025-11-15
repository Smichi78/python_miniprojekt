# calculator.py
# Einfache Rechenmaschine mit Addition, Subtraktion, Multiplikation und Division

def addiere(a, b):
    return a + b

def subtrahiere(a, b):
    return a - b

def multipliziere(a, b):
    return a * b

def dividiere(a, b):
    if b == 0:
        return "Fehler: Division durch 0 ist nicht erlaubt!"
    return a / b

# Ab hier nur ausführen, wenn die Datei direkt gestartet wird
if __name__ == "__main__":
    print("Willkommen zu Michaels Taschenrechner!")

    while True:
        print("\nWähle eine Operation:")
        print("1: Addition")
        print("2: Subtraktion")
        print("3: Multiplikation")
        print("4: Division")
        print("5: Beenden")

        wahl = input("Deine Auswahl: ")

        if wahl == "5":
            print("Taschenrechner wird beendet. Auf Wiedersehen!")
            break

        zahl1 = float(input("Erste Zahl: "))
        zahl2 = float(input("Zweite Zahl: "))

        if wahl == "1":
            ergebnis = addiere(zahl1, zahl2)
        elif wahl == "2":
            ergebnis = subtrahiere(zahl1, zahl2)
        elif wahl == "3":
            ergebnis = multipliziere(zahl1, zahl2)
        elif wahl == "4":
            ergebnis = dividiere(zahl1, zahl2)
        else:
            ergebnis = "Ungültige Eingabe!"

        print("Ergebnis:", ergebnis)
