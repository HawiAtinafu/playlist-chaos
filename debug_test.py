from playlist_logic import most_common_artist

songs = [
    {"title": "Song1", "artist": "Drake"},
    {"title": "Song2", "artist": "Drake"},
    {"title": "Song3", "artist": "Taylor Swift"},
    {"title": "Song4", "artist": "Taylor Swift"},
]

result = most_common_artist(songs)

print(result)