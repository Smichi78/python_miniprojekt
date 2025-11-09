# sender.py
# Dieses Programm sendet einfache Textnachrichten an eine Datei

def sende_nachricht(text):
    with open("nachrichten.txt", "a") as datei:
        datei.write(text + "\n")
    print(f"Nachricht gesendet: {text}")

if __name__ == "__main__":
    while True:
        eingabe = input("Was soll gesendet werden? (exit zum Beenden): ")
        if eingabe.lower() == "exit":
            print("Sender beendet.")
            break
        sende_nachricht(eingabe)
  