"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from .recommender import load_songs, recommend_songs


def print_recommendations(recommendations, user_prefs: dict, profile_name: str) -> None:
    """Prints a formatted recommendation list to the terminal."""
    width = 72
    print()
    print("=" * width)
    print(f"  MUSIC RECOMMENDER — {profile_name.upper()}")
    print(f"  Genre: {user_prefs.get('genre')}  |  "
          f"Mood: {user_prefs.get('mood')}  |  "
          f"Energy: {user_prefs.get('target_energy')}  |  "
          f"Valence: {user_prefs.get('target_valence')}  |  "
          f"Tempo: {user_prefs.get('target_tempo')} BPM")
    print("=" * width)

    for rank, (song, score, explanation) in enumerate(recommendations, start=1):
        bar_filled = int((score / 6.0) * 20)
        bar = "#" * bar_filled + "-" * (20 - bar_filled)
        print(f"\n  #{rank}  {song['title']}  —  {song['artist']}")
        print(f"       Score: {score:.2f} / 6.00  [{bar}]")
        for reason in explanation.split(" | "):
            print(f"         • {reason}")

    print()
    print("=" * width)
    print()


def main() -> None:
    songs = load_songs("data/songs.csv")

    # Profile A: pop/happy listener (default verification profile)
    user_prefs_pop = {
        "genre": "pop",
        "mood": "happy",
        "target_energy": 0.82,
        "target_valence": 0.84,
        "target_tempo": 120,
    }

    # Profile B: high-intensity rock listener
    user_prefs_rock = {
        "genre": "rock",
        "mood": "intense",
        "target_energy": 0.90,
        "target_valence": 0.45,
        "target_tempo": 150,
    }

    # Profile C: chill study/lofi listener
    user_prefs_lofi = {
        "genre": "lofi",
        "mood": "chill",
        "target_energy": 0.38,
        "target_valence": 0.58,
        "target_tempo": 75,
    }

    # --- Run with pop/happy profile for CLI verification ---
    user_prefs = user_prefs_pop
    profile_name = "Pop / Happy"

    recommendations = recommend_songs(user_prefs, songs, k=5)
    print_recommendations(recommendations, user_prefs, profile_name)


if __name__ == "__main__":
    main()
