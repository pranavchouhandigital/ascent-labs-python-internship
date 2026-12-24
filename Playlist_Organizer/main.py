
import random
import json
import os

print("================================")
print("       PLAYLIST ORGANIZER")
print("================================")

# Load existing playlist
if os.path.exists("playlist.json"):
    with open("playlist.json", "r") as file:
        songs = json.load(file)

    print("\nPrevious playlist loaded successfully!")

else:
    songs = ["Believer", "Perfect", "Faded", "Night Changes"]
    print("\nStarting a new playlist!")

# Main menu
while True:

    print("\n========== MAIN MENU ==========")
    print("1. Display Playlist")
    print("2. Add Song")
    print("3. Remove Song")
    print("4. Shuffle Playlist")
    print("5. Sort Playlist")
    print("6. Find Longest Song Title")
    print("7. Save Playlist")
    print("8. Exit")

    choice = input("\nEnter your choice (1-8): ")

    # Display playlist
    if choice == "1":

        print("\nYour Playlist:")

        if songs:
            for song in songs:
                print("-", song)
        else:
            print("Your playlist is empty!")

    # Add song
    elif choice == "2":

        new_song = input("Enter song name: ")

        if new_song.strip():
            songs.append(new_song.strip())
            print("Song added successfully!")
        else:
            print("Song name cannot be empty!")

    # Remove song
    elif choice == "3":

        remove_song = input("Enter song to remove: ")

        if remove_song in songs:
            songs.remove(remove_song)
            print("Song removed successfully!")
        else:
            print("Song not found!")

    # Shuffle playlist
    elif choice == "4":

        random.shuffle(songs)
        print("Playlist shuffled successfully!")

    # Sort playlist
    elif choice == "5":

        songs.sort()
        print("Playlist sorted alphabetically!")

    # Find longest song title
    elif choice == "6":

        if songs:
            longest_song = max(songs, key=len)

            print("Longest Song:", longest_song)
            print("Characters:", len(longest_song))
        else:
            print("Your playlist is empty!")

    # Save playlist
    elif choice == "7":

        with open("playlist.json", "w") as file:
            json.dump(songs, file, indent=4)

        print("Playlist saved successfully!")

    # Exit program
    elif choice == "8":

        with open("playlist.json", "w") as file:
            json.dump(songs, file, indent=4)

        print("Playlist saved. Goodbye!")
        break

    else:
        print("Invalid choice! Please enter a number between 1 and 8.")
