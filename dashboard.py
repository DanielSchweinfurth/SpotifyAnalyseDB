import streamlit as st
import pandas as pd
from sqlalchemy import create_engine
import plotly.express as px

# Seite konfigurieren
st.set_page_config(page_title="Spotify Family Dashboard", layout="wide")

# Verbindung zur Datenbank
engine = create_engine('postgresql://postgres:admin@localhost:5432/spotify_analytics')

@st.cache_data
def load_data():
    # Wir laden die wichtigsten Spalten
    query = """
    SELECT ts, user_name, master_metadata_track_name, 
           master_metadata_album_artist_name, minutes_played 
    FROM streams
    """
    df = pd.read_sql(query, engine)
    df['ts'] = pd.to_datetime(df['ts'], utc=True)
    return df

df = load_data()

# --- SIDEBAR ---
st.sidebar.header("Filter")
users = st.sidebar.multiselect("User auswählen", options=df['user_name'].unique(), default=df['user_name'].unique())

mask = df['user_name'].isin(users)
filtered_df = df[mask]

# --- HAUPTSEITE ---
st.title("🎵 Spotify Analytics Dashboard")

# --- NEU: MEISTGEHÖRTE LIEDER PRO USER ---
st.subheader("🏆 Die Spitzenreiter (Meistgehörte Lieder)")
cols = st.columns(len(users)) if len(users) > 0 else st.columns(1)

for i, user in enumerate(users):
    with cols[i]:
        # Top Lied für diesen speziellen User finden
        user_tracks = filtered_df[filtered_df['user_name'] == user]
        if not user_tracks.empty:
            top_track = user_tracks.groupby(['master_metadata_track_name', 'master_metadata_album_artist_name']).size().reset_index(name='plays')
            top_track = top_track.sort_values('plays', ascending=False).iloc[0]
            
            st.info(f"**{user}'s Nummer 1:**")
            st.write(f"🎧 **{top_track['master_metadata_track_name']}**")
            st.write(f"🎤 {top_track['master_metadata_album_artist_name']}")
            st.write(f"🔢 {top_track['plays']} Mal abgespielt")

st.divider()

# --- METRIKEN (KPIs) ---
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Gesamt-Streams", f"{len(filtered_df):,}")
with col2:
    total_hours = filtered_df['minutes_played'].sum() / 60
    st.metric("Gehörte Stunden", f"{total_hours:,.0f}h")
with col3:
    unique_artists = filtered_df['master_metadata_album_artist_name'].nunique()
    st.metric("Verschiedene Künstler", unique_artists)

# --- CHARTS ---
row1_col1, row1_col2 = st.columns(2)

with row1_col1:
    st.subheader("Top 10 Künstler (nach Zeit)")
    top_artists = filtered_df.groupby('master_metadata_album_artist_name')['minutes_played'].sum().sort_values(ascending=False).head(10).reset_index()
    fig_artists = px.bar(top_artists, x='minutes_played', y='master_metadata_album_artist_name', 
                         orientation='h', labels={'minutes_played':'Minuten', 'master_metadata_album_artist_name':'Künstler'},
                         color='minutes_played', color_continuous_scale='Greens')
    st.plotly_chart(fig_artists, use_container_width=True)

with row1_col2:
    st.subheader("Hörverhalten nach Uhrzeit")
    filtered_df['hour'] = filtered_df['ts'].dt.hour
    hourly_data = filtered_df.groupby(['hour', 'user_name']).size().reset_index(name='count')
    fig_hour = px.line(hourly_data, x='hour', y='count', color='user_name', markers=True,
                       labels={'hour':'Uhrzeit', 'count':'Anzahl Songs'})
    st.plotly_chart(fig_hour, use_container_width=True)

# --- NEU: TOP 10 LIEDER TABELLE ---
st.subheader("🔝 Top 10 Lieder im ausgewählten Zeitraum")
top_10_songs = filtered_df.groupby(['master_metadata_track_name', 'master_metadata_album_artist_name', 'user_name']).size().reset_index(name='Abspielungen')
top_10_songs = top_10_songs.sort_values('Abspielungen', ascending=False).head(10)
st.table(top_10_songs)