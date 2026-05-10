import json
import glob

# 1. Suche nach allen Dateien, die mit "Streaming_History_Audio_" beginnen und mit ".json" enden
# Falls deine Dateien anders heißen, kannst du das Muster hier anpassen, z.B. '*.json'
dateien = glob.glob('Streaming_History_Audio_*.json')

# Hier sammeln wir alle Einträge
alle_daten = []

print(f"{len(dateien)} Dateien gefunden. Starte Zusammenführung...")

# 2. Gehe jede Datei durch, öffne sie und hänge die Daten an unsere Hauptliste an
for datei in dateien:
    print(f"Lese {datei}...")
    with open(datei, 'r', encoding='utf-8') as f:
        daten = json.load(f)
        alle_daten.extend(daten)  # 'extend' fügt die Liste der Hauptliste hinzu

# 3. Speichere die gesammelten Daten in einer brandneuen Datei
ausgabe_datei = 'Streaming_History_All.json'
print(f"\nSchreibe alle {len(alle_daten)} Einträge in {ausgabe_datei}...")

with open(ausgabe_datei, 'w', encoding='utf-8') as f:
    json.dump(alle_daten, f, indent=2)

print("Fertig! Deine Master-JSON-Datei ist erstellt.")