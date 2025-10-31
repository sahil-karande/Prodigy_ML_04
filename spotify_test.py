import spotipy
from spotipy.oauth2 import SpotifyOAuth

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="b995e75ea5e44694bd9c556758a892ba",
    client_secret="2a476e73915d43b88130d53eafc75aca",
    redirect_uri = "https://spotify-token-auth.glitch.me/callback",
    scope="user-modify-playback-state,user-read-playback-state,user-read-currently-playing"
))

current = sp.current_playback()

if current:
    print("✅ Connected to Spotify successfully!")
    print(f"Currently playing: {current['item']['name']} by {current['item']['artists'][0]['name']}")
else:
    print("⚠️ No playback detected — open Spotify and play a song on your account.")
