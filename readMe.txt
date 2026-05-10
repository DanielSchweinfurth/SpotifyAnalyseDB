# 🎵 Spotify Family Analytics Dashboard

Ein End-to-End Data Engineering & Business Analytics Projekt. Dieses Tool ermöglicht es, Spotify-Streaming-Daten von mehreren Nutzern (z. B. Familienmitgliedern) zu konsolidieren, in einer PostgreSQL-Datenbank (Data Warehouse) zu speichern und über ein interaktives Streamlit-Dashboard zu analysieren.

## 🚀 Features
- **ETL-Pipeline:** Automatisierter Import von Spotify-JSON-Rohdaten.
- **Data Warehousing:** Strukturierte Speicherung in PostgreSQL mit ACID-Konformität.
- **Multi-User Support:** Vergleich von Hörgewohnheiten zwischen verschiedenen Profilen.
- **Interaktive BI:** Live-Dashboard mit Filteroptionen für Künstler, Zeiträume und User.
- **Data Cleansing:** Automatische Trennung von Musik- und Podcast-Daten.

## 🛠 Tech Stack
- **Sprache:** Python 3.x
- **Datenbank:** PostgreSQL (Lokal oder Cloud)
- **Bibliotheken:** Pandas, SQLAlchemy, Psycopg2, Streamlit, Plotly
- **Visualisierung:** Plotly Express

## 📋 Voraussetzungen
- Installiertes [PostgreSQL](https://www.postgresql.org/) & [pgAdmin 4](https://www.pgadmin.org/)
- Spotify-Daten-Export (Anzufordern in den Spotify-Kontoeinstellungen -> Datenschutz)

## 🔧 Installation & Setup

### 1. Repository klonen & Umgebung einrichten
```bash
# Ordner erstellen und betreten
mkdir spotify_analytics && cd spotify_analytics

# Virtuelle Umgebung erstellen
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Abhängigkeiten installieren
pip install pandas sqlalchemy psycopg2 streamlit plotly
