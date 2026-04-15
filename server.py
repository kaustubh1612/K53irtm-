"""Mood Music Recommender — run: python server.py  →  http://localhost:5000"""
from flask import Flask, jsonify, send_from_directory, request
from urllib.parse import quote_plus
import random, os

app = Flask(__name__)

LIBRARY = {
    "happy":     [("Happy", "Pharrell Williams"), ("Walking on Sunshine", "Katrina & The Waves"),
                  ("Uptown Funk", "Bruno Mars"), ("Good as Hell", "Lizzo"), ("Shake It Off", "Taylor Swift")],
    "sad":       [("Someone Like You", "Adele"), ("Fix You", "Coldplay"), ("Hurt", "Johnny Cash"),
                  ("Skinny Love", "Bon Iver"), ("The Night We Met", "Lord Huron")],
    "energetic": [("Stronger", "Kanye West"), ("Eye of the Tiger", "Survivor"), ("Thunderstruck", "AC/DC"),
                  ("Lose Yourself", "Eminem"), ("Don't Stop Me Now", "Queen")],
    "calm":      [("Weightless", "Marconi Union"), ("Clair de Lune", "Debussy"), ("Holocene", "Bon Iver"),
                  ("River Flows in You", "Yiruma"), ("Saturn", "Sleeping At Last")],
    "romantic":  [("Perfect", "Ed Sheeran"), ("All of Me", "John Legend"), ("At Last", "Etta James"),
                  ("Thinking Out Loud", "Ed Sheeran"), ("Lover", "Taylor Swift")],
    "focused":   [("Strobe", "Deadmau5"), ("Time", "Hans Zimmer"), ("Experience", "Ludovico Einaudi"),
                  ("Nuvole Bianche", "Ludovico Einaudi"), ("Intro", "The xx")],
    "angry":     [("Killing in the Name", "Rage Against the Machine"), ("Break Stuff", "Limp Bizkit"),
                  ("Last Resort", "Papa Roach"), ("Chop Suey!", "System of a Down"), ("Duality", "Slipknot")],
    "nostalgic": [("Vienna", "Billy Joel"), ("Landslide", "Fleetwood Mac"), ("Yesterday", "The Beatles"),
                  ("Africa", "Toto"), ("Take On Me", "a-ha")],
}

@app.route("/")
def index():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), "index.html")

@app.route("/api/moods")
def moods():
    return jsonify(sorted(LIBRARY))

@app.route("/api/recommend")
def recommend():
    mood = request.args.get("mood", "").lower().strip()
    if mood not in LIBRARY:
        return jsonify({"error": "Unknown mood"}), 400
    picks = random.sample(LIBRARY[mood], min(5, len(LIBRARY[mood])))
    return jsonify({"mood": mood, "songs": [
        {"title": t, "artist": a,
         "youtube": f"https://www.youtube.com/results?search_query={quote_plus(t+' '+a)}"}
        for t, a in picks
    ]})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
