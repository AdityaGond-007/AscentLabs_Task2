
import random
import json
import os

FILE_NAME = "songs.json"

def load_songs():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                songs = json.load(file)

            if isinstance(songs, list) and all(
                isinstance(song, str) for song in songs
            ):
                print("Previous playlist loaded successfully!")
                return songs

            print("Invalid playlist data. Starting with an empty playlist.")

        except (json.JSONDecodeError, OSError):
            print("Could not load playlist. Starting with an empty playlist.")

    return []


def save_songs(songs):
    try:
        with open(FILE_NAME, "w") as file:
            json.dump(songs, file, indent=4)
    except OSError:
        print("Error: Could not save the playlist.")


def show_songs(songs):
    if not songs:
        print("\nYour playlist is empty!")
    else:
        print("\nYour Playlist:")
        for number, song in enumerate(songs, start=1):
            print(f"{number}. {song}")

def add_song(songs):
    song = input("Enter song name: ").strip()

    if song:
        songs.append(song)
        save_songs(songs)
        print(f"'{song}' added successfully!")
    else:
        print("Song name cannot be empty.")


def remove_song(songs):
    song = input("Enter song name to remove: ").strip()

    for existing_song in songs:
        if existing_song.casefold() == song.casefold():
            songs.remove(existing_song)
            save_songs(songs)
            print(f"'{existing_song}' removed successfully!")
            return

    print("Song not found in your playlist.")


def shuffle_songs(songs):
    if songs:
        random.shuffle(songs)
        save_songs(songs)
        print("Playlist shuffled successfully!")
        show_songs(songs)
    else:
        print("Your playlist is empty!")


def sort_songs(songs):
    songs.sort(key=str.casefold)
    save_songs(songs)
    print("Playlist sorted alphabetically!")
    show_songs(songs)


def longest_song(songs):
    if not songs:
        print("Your playlist is empty!")
        return

    longest = max(songs, key=len)
    print(f"Longest song title: {longest}")
    print(f"Number of characters: {len(longest)}")

songs = load_songs()

while True:
    print("\n===== SONG PLAYLIST MANAGER =====")
    print("1. Add Song")
    print("2. Remove Song")
    print("3. Shuffle Playlist")
    print("4. Sort Alphabetically")
    print("5. Find Longest Song Title")
    print("6. View Playlist")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ").strip()

    if choice == "1":
        add_song(songs)

    elif choice == "2":
        remove_song(songs)

    elif choice == "3":
        shuffle_songs(songs)

    elif choice == "4":
        sort_songs(songs)

    elif choice == "5":
        longest_song(songs)

    elif choice == "6":
        show_songs(songs)

    elif choice == "7":
        save_songs(songs)
        print("Playlist saved. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number from 1 to 7.")
