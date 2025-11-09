# empfaenger.py
# Dieses Programm liest die gesendeten Nachrichten und zeigt sie an

import time

def empfange_nachrichten():
    bereits_gelesen = 0
    while True:
        try:
            with open("nachrichten.txt", "r") as datei:
                zeilen = datei.readlines()
                neue_zeilen = zeilen[bereits_gelesen:]
                for zeile in neue_zeilen:
                    print(f"Empfangen: {zeile.strip()}")
                bereits_gelesen = len(zeilen)
        except FileNotFoundError:
            pass  # Datei existiert noch nicht
        time.sleep(1)

if __name__ == "__main__":
    print("Empfänger läuft... (STRG+C zum Beenden)")
    empfange_nachrichten()
