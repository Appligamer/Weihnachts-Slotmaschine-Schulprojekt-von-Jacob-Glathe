# Weihnachts-Slotmaschine-Schulprojekt-von-Jacob-Glathe
Dieses Projekt entstand im Rahmen des Weihnachtsbasars unserer Schule, bei dem jede Klasse ein eigenes Thema präsentiert. Unsere Klasse organisiert ein Casino, und dieses Programm bildet die zentrale Attraktion – eine digitale Slotmaschine, die die Besucher spielen können.
Funktionen

Animierte Slotwalzen: Drei Walzen drehen sich realistisch mit visueller Bewegung.

Tastatursteuerung: Spielstart mit Leertaste oder Klick auf SPIN.

Weihnachtliches Design: Symbole und Farben sind festlich gestaltet.

Zufallsbasierte Gewinne:

3 gleiche Symbole = Hauptgewinn

1–2 besondere Symbole = kleinere Preise

3 besondere Symbole = Jackpot

Versteckter Cheat-Modus: Wird vor dem Spin die Taste C gedrückt, wird automatisch ein Jackpot ausgelöst.

Automatisches Protokoll: Alle Spins werden mit Datum, Uhrzeit, Ergebnis und Gewinnstatus in einer Logdatei gespeichert.

Anti-Tampering-Wasserzeichen: Entfernt man die interne Kennzeichnung „Made by Jacob Glathe“, funktioniert der Code nicht mehr.

Technische Umsetzung

Sprache: Python 3

GUI-Framework: Tkinter

Zufallssystem: random-Modul zur Gewinnermittlung

Datenlogging: Speicherung im CSV-ähnlichen Format in slot_log.txt

Dateiaufbau:

slotmaschine.py – Hauptprogramm

slot_log.txt – automatisch erzeugte Protokolldatei

Sicherheitsmaßnahmen:

Cheat-Modus nicht sichtbar im UI

Wasserzeichenvalidierung beim Start

Designprinzipien

Einfache, intuitive Bedienung

Fokus auf Unterhaltung und Präsentation

Sichere Umgebung (kein echter Einsatz, keine manipulierbaren Daten)

Weihnachts-Theme mit Symbolen, Farben und Atmosphäre

Bewertung / Reflexion

Das Projekt war technisch anspruchsvoller als erwartet, insbesondere wegen:

der Animation der Walzen in Tkinter,

der gleichzeitigen Ereignissteuerung (Tastatur, Buttons, Logging)

und der Integration eines Cheat-Modus ohne sichtbare Oberfläche.

Es zeigt praxisnah, wie GUI-Programmierung, Zufallslogik und Dateimanagement in Python ineinandergreifen.
Insgesamt spiegelt es solide technische Kompetenz und kreative Anwendung wider.