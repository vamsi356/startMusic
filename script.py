import pygame
import os
from tkinter import Tk, filedialog

# Initialize pygame mixer
pygame.mixer.init()

# Load a track
def load_track(file_path):
    pygame.mixer.music.load(file_path)
    print(f"Loaded: {os.path.basename(file_path)}")

# Play the loaded track
def play_track():
    pygame.mixer.music.play()
    print("Playback started")

# Pause the track
def pause_track():
    pygame.mixer.music.pause()
    print("Playback paused")

# Resume the track
def resume_track():
    pygame.mixer.music.unpause()
    print("Playback resumed")

# Stop the track
def stop_track():
    pygame.mixer.music.stop()
    print("Playback stopped")

# Set volume (0.0 to 1.0)
def set_volume(volume):
    pygame.mixer.music.set_volume(volume)
    print(f"Volume set to: {volume * 100}%")

# Main loop
def main():
    root = Tk()
    root.withdraw()  # Hide the root window

    print("Select a music file to play")
    file_path = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3;*.wav")])

    if file_path:
        load_track(file_path)
        set_volume(0.5)  # Set initial volume to 50%

        while True:
            command = input("Enter command (play/pause/resume/stop/quit): ").strip().lower()

            if command == "play":
                play_track()
            elif command == "pause":
                pause_track()
            elif command == "resume":
                resume_track()
            elif command == "stop":
                stop_track()
            elif command == "quit":
                stop_track()
                break
            else:
                print("Unknown command. Please enter play, pause, resume, stop, or quit.")
    else:
        print("No file selected")

    pygame.mixer.quit()

if __name__ == "__main__":
    main()
