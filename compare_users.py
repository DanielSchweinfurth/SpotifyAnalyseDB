import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Verbindung zur Datenbank herstellen
engine = create_engine('postgresql://postgres:admin@localhost:5432/spotify_analytics')

# 2. Daten auslesen
print("Lese Daten von allen Usern aus der Datenbank...")
query = "SELECT ts, user_name, minutes_played FROM streams"
df = pd.read_sql(query, engine)

# Datumsformat sicherstellen (inklusive Zeitzonen-Fix von vorhin!)
df['ts'] = pd.to_datetime(df['ts'], utc=True)

print(f"Erfolgreich {len(df)} Streams geladen! Berechne Vergleiche...")

# --- DIAGRAMM 1: Wer hört insgesamt mehr Musik? ---
plt.figure(figsize=(8, 6))
sns.set_theme(style="whitegrid")

# Wir gruppieren nach User und summieren die Minuten auf
total_minutes = df.groupby('user_name')['minutes_played'].sum().reset_index()

# Balkendiagramm
sns.barplot(data=total_minutes, x='user_name', y='minutes_played', hue='user_name', palette="Set2", legend=False)
plt.title("Wer hört mehr Musik? (Gesamte Minuten)", fontsize=16)
plt.xlabel("User", fontsize=12)
plt.ylabel("Gehörte Minuten", fontsize=12)
plt.tight_layout()

# Zeigt das erste Diagramm an (Programm wartet, bis du das Fenster schließt)
plt.show()


# --- DIAGRAMM 2: Der Tagesrhythmus im Vergleich ---
plt.figure(figsize=(12, 6))

# Wir extrahieren die Stunde (0-23)
df['hour'] = df['ts'].dt.hour

# Wir zählen die Streams pro User und pro Stunde
# reset_index() macht daraus eine saubere Tabelle, die seaborn versteht
hourly_activity = df.groupby(['user_name', 'hour']).size().reset_index(name='stream_count')

# Liniendiagramm mit 'hue="user_name"' - das zaubert automatisch eine Linie pro User!
sns.lineplot(data=hourly_activity, x='hour', y='stream_count', hue='user_name', marker="o", linewidth=2.5, palette="Set2")

plt.title("Wann hören wir Musik? (Aktivität nach Uhrzeit)", fontsize=16)
plt.xlabel("Uhrzeit (0-23 Uhr)", fontsize=12)
plt.ylabel("Anzahl abgespielter Songs", fontsize=12)
plt.xticks(range(0, 24)) 
plt.grid(True)
plt.tight_layout()

# Zeigt das zweite Diagramm an
plt.show()