import tkinter as tk
import random
import time
from datetime import datetime
import sys
import os

# ---------------------------
# W A T E R M A R K   (unbedingt belassen)
# ---------------------------
# GEMACHT_VON_JACOB_GLATHE_2025
WATERMARK_TOKEN = "GEMACHT_VON_JACOB_GLATHE_2025"
# ---------------------------
# Ende Watermark
# ---------------------------

# --- Selbstintegritätsprüfung: prüft, ob das Wasserzeichen im Quelltext vorhanden ist.
def check_watermark():
    try:
        # Pfad zur aktuellen Datei
        current_file = os.path.abspath(__file__)
        with open(current_file, "r", encoding="utf-8") as f:
            content = f.read()
        if WATERMARK_TOKEN not in content:
            # Wenn Token fehlt: sofort beenden (ohne das UI zu starten)
            print("Fehler: Watermark fehlt. Das Programm wird beendet.")
            sys.exit(1)
    except Exception as e:
        # Wenn wir die Datei nicht lesen können (z. B. PyInstaller oder Berechtigungen),
        # abbrechen, um Manipulationen zu vermeiden.
        print(f"Fehler bei Watermark-Prüfung: {e}")
        sys.exit(1)

# Prüfe Watermark sofort beim Start
check_watermark()

# ---------------------------
# Slotmaschine mit Logging, Cheat & Weihnachts-Theme
# ---------------------------

# --- Fenster-Setup ---
root = tk.Tk()
root.title("Weihnachts-Slotmaschine")
root.attributes("-fullscreen", True)
root.configure(bg="#102030")

# --- Symbole ---
symbols = ["🎅", "🎄", "🎁", "⛄", "⭐"]
special_symbol = "⭐"

# --- Variablen ---
cheat_mode = False
log_file = "casino_log.txt"

# --- GUI-Elemente ---
label_title = tk.Label(
    root,
    text="Weihnachts-Slotmaschine",
    font=("Arial", 36, "bold"),
    fg="gold",
    bg="#102030"
)
label_title.pack(pady=30)

label_result = tk.Label(
    root,
    text="🎰 🎰 🎰",
    font=("Arial", 100),
    bg="#102030",
    fg="white"
)
label_result.pack(pady=50)

label_message = tk.Label(
    root,
    text="",
    font=("Arial", 28, "bold"),
    fg="gold",
    bg="#102030"
)
label_message.pack(pady=20)

# Sichtbares Wasserzeichen im UI (fest, sollte nicht entfernt werden)
watermark_label = tk.Label(
    root,
    text="Made by Jacob Glathe",
    font=("Arial", 12, "italic"),
    fg="#cccccc",
    bg="#102030"
)
# Platzierung unten rechts
watermark_label.place(relx=0.995, rely=0.995, anchor="se")


# --- Logging-Funktion ---
def log_result(result, outcome, cheat_used):
    """Schreibt einen Eintrag ins Protokoll."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = f"[{timestamp}] {result} -> {outcome} {'(CHEAT)' if cheat_used else ''}\n"
    try:
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(entry)
    except Exception as e:
        # Log-Fehler dürfen das Spiel nicht crashen
        print(f"Log-Fehler: {e}")


# --- Animation & Logik ---
def roll_animation():
    """Zeigt kurze Drehanimation mit abgestuften Delays."""
    for delay in [0.05] * 5 + [0.08] * 5 + [0.12] * 5:
        r1, r2, r3 = random.choices(symbols, k=3)
        label_result.config(text=f"{r1} {r2} {r3}")
        root.update_idletasks()
        time.sleep(delay)


def spin():
    """Startet einen Spin und wertet das Ergebnis aus."""
    global cheat_mode
    label_message.config(text="")
    roll_animation()

    cheat_used = cheat_mode
    result = None

    if cheat_mode:
        # Cheat: garantiert Jackpot
        result = [special_symbol, special_symbol, special_symbol]
        cheat_mode = False
    else:
        # Standardwahrscheinlichkeiten (ca. 10–12 % Gewinnrate)
        chance = random.random()

        if chance < 0.10:
            # Gewinnversuch: mehrere Subfälle
            roll_type = random.random()
            if roll_type < 0.15:
                # Jackpot (sehr selten)
                result = [special_symbol, special_symbol, special_symbol]
            elif roll_type < 0.45:
                # Drei gleiche normale Symbole
                normal = random.choice([s for s in symbols if s != special_symbol])
                result = [normal, normal, normal]
            elif roll_type < 0.70:
                # Zwei Sterne
                result = [special_symbol, special_symbol, random.choice(symbols)]
                random.shuffle(result)
            else:
                # Ein Stern
                result = [special_symbol, random.choice(symbols), random.choice(symbols)]
                random.shuffle(result)
        else:
            # Verlustfall: stelle sicher, dass kein versteckter Gewinn entsteht
            while True:
                result = random.choices(symbols, k=3)
                # Vermeide unabsichtliche drei Gleiche oder Sterne
                if not (len(set(result)) == 1 or result.count(special_symbol) >= 1):
                    break

    # Ergebnis anzeigen
    label_result.config(text=f"{result[0]} {result[1]} {result[2]}")
    outcome = check_result(result)
    log_result(result, outcome, cheat_used)


def check_result(result):
    """Bestimmt Gewinn und zeigt Nachricht."""
    if all(s == result[0] for s in result):
        if result[0] == special_symbol:
            outcome = "Preis 3 (Jackpot)"
            label_message.config(text="Jackpot! Preis 3!")
        else:
            outcome = "Preis 2 (Drei gleiche)"
            label_message.config(text="Drei gleiche! Preis 2!")
    elif result.count(special_symbol) == 2:
        outcome = "Preis 2 (Zwei Sterne)"
        label_message.config(text="Preis 2 (Zwei Sterne)")
    elif result.count(special_symbol) == 1:
        outcome = "Preis 1 (Ein Stern)"
        label_message.config(text="Preis 1 (Ein Stern)")
    else:
        outcome = "Verloren"
        label_message.config(text="Leider verloren")
    return outcome


def toggle_cheat(event=None):
    """Aktiviert Cheat-Modus (unsichtbar, keine Rückmeldung)."""
    global cheat_mode
    cheat_mode = True


def handle_keypress(event):
    """Ermöglicht Steuerung über Leertaste."""
    if event.keysym == "space":
        spin()


# --- Buttons ---
button_spin = tk.Button(
    root,
    text="SPIN",
    font=("Arial", 30, "bold"),
    command=spin,
    bg="#b22222",
    fg="white",
    relief="raised",
    bd=5
)
button_spin.pack(pady=20)

button_exit = tk.Button(
    root,
    text="Beenden",
    font=("Arial", 16),
    command=root.destroy,
    bg="gray",
    fg="white"
)
button_exit.pack(pady=6)

# --- Unsichtbarer Cheat-Button oben rechts (bleibt zusätzlich) ---
hidden_button = tk.Button(
    root,
    text="",
    command=toggle_cheat,
    bg="#102030",
    fg="#102030",
    bd=0,
    highlightthickness=0,
    activebackground="#102030"
)
hidden_button.place(relx=0.995, rely=0.005, anchor="ne")

# --- Tastenevents ---
root.bind("<space>", handle_keypress)
root.bind("c", toggle_cheat)

# --- Start der App ---
root.mainloop()

