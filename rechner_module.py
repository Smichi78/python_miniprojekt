# rechner_module.py
# Dieses Skript nutzt Funktionen aus calculator.py

import calculator  # importiert das komplette Modul calculator.py
import hilfsfunktion #importiert die hilfsfunktion

# Zahlen definieren
a = 10
b = 5

# Funktionen aus dem importierten Modul verwenden
print("Addition:", calculator.addiere(a, b))
print("Subtraktion:", calculator.subtrahiere(a, b))
print("Multiplikation:", calculator.multipliziere(a, b))
print("Division:", calculator.dividiere(a, b))
print (hilfsfunktion.begruessung("Michael"))
