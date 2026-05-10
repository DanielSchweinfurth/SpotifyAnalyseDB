import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.types import Text

dateiname = 'Streaming_History_All.json'
print(f"Lese Daten aus {dateiname}...")
df = pd.read_json(dateiname)

# 1. Namen festlegen
df['user_name'] = 'Felix' 

# 2. Daten bereinigen
print("Bereinige Daten...")
df['ts'] = pd.to_datetime(df['ts'], utc=True)
df['minutes_played'] = df['ms_played'] / 60000.0

# 3. Verbindung herstellen
engine = create_engine('postgresql://postgres:admin@localhost:5432/spotify_analytics')

# --- DER FIX ---
# Wir zwingen Pandas und Postgres, diese Spalten IMMER als Text zu behandeln.
text_spalten = {
    'episode_name': Text(),
    'episode_show_name': Text(),
    'spotify_episode_uri': Text(),
    'audiobook_title': Text(),
    'audiobook_uri': Text(),
    'audiobook_chapter_uri': Text(),
    'audiobook_chapter_title': Text(),
    'reason_start': Text(),
    'reason_end': Text()
}

# 4. In die Postgres Datenbank schreiben
print(f"Lade Daten von {df['user_name'].iloc[0]} in die Datenbank...")
df.to_sql('streams', engine, if_exists='append', index=False, dtype=text_spalten)

print(f"Erfolg! {len(df)} Streams von User '{df['user_name'].iloc[0]}' hochgeladen.")