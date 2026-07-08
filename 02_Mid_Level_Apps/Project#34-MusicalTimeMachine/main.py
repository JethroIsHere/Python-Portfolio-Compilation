import os

import requests
from bs4 import BeautifulSoup
import spotipy
from spotipy.oauth2 import SpotifyOAuth
from dotenv import load_dotenv

load_dotenv(dotenv_path="secret.env")

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=os.environ.get("CLIENT_ID"),
    client_secret=os.environ.get("CLIENT_SECRET"),
    redirect_uri=os.environ.get("REDIRECT_URL"),
    scope="playlist-modify-private"
))

my_browser = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'

time = input("Which date would you like to travel to? (In YYYY-MM-DD format.) ")
billboard_website = f'https://www.billboard.com/charts/hot-100/{time}/'
headers = {
    "User-Agent": my_browser}


resp = requests.get(billboard_website, headers=headers)
soup = BeautifulSoup(resp.text, "html.parser")
titles = []
for tag in soup.select("li.o-chart-results-list__item h3"):
    title = tag.get_text(strip=True)
    if title:
        titles.append(title)

titles = titles[:100]

for i, title in enumerate(titles, 1):
    print(f"{i}. {title}")

user = sp.current_user()
print(f"Logged in as: {user['display_name']}")
print(f"Your user id is {user["id"]}")

#----------------------------------------------------------------------------------------------------
playlist = sp.user_playlist_create(user=user["id"], name=f"{time} Billboard Hot 100", public=False)
playlist_id = playlist["id"]

track_uris = []
unavailable_songs = []

for song in titles:
    try:
        result = sp.search(q=song, type="track", limit=1)
        tracks = result["tracks"]["items"]
        if tracks:
            track_uri = tracks[0]["uri"]
            track_uris.append(track_uri)
        else:
            unavailable_songs.append(song)
            print(f"⚠️ Not found on Spotify: {song}")
    except Exception as e:
        unavailable_songs.append(song)
        print(f"❌ Error searching for '{song}': {e}")

for i in range(0, len(track_uris), 100):
    sp.playlist_add_items(playlist_id, track_uris[i:i+100])

print(f"\n🎵 Created playlist: {playlist['name']} with {len(track_uris)} songs.")
if unavailable_songs:
    print(f"\n🚫 {len(unavailable_songs)} songs couldn't be added:")
    for song in unavailable_songs:
        print(f" - {song}")

