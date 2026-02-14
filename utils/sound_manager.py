import os
import pygame
from gtts import gTTS
import time

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sound_dir = "py_naruto_hands/assets/sounds"
        if not os.path.exists(self.sound_dir):
            os.makedirs(self.sound_dir)
        
        # Dictionary of Jutsu Name -> Text to speak (Japanese Romaji/Kanji for accent)
        self.vocals = {
            "TIGER": {"text": "Katon! Goukakyuu no Jutsu", "lang": "ja"},
            "PALM": {"text": "Rasengan!", "lang": "ja"},
            "FIST": {"text": "Chidori!", "lang": "ja"},
            "PEACE": {"text": "Kage Bunshin no Jutsu", "lang": "ja"},
        }
        
        self.sounds = {}
        self._generate_sounds()
        self.last_played = 0
        self.cooldown = 3.0 # Seconds between shouts

    def _generate_sounds(self):
        """ Checks if mp3 exists, if not, generates it using gTTS """
        print("Initializing Sound System (Generating Vocals)...")
        for key, data in self.vocals.items():
            filename = f"{self.sound_dir}/{key}.mp3"
            if not os.path.exists(filename):
                print(f"Generating voice for {key}...")
                try:
                    tts = gTTS(text=data["text"], lang=data["lang"])
                    tts.save(filename)
                except Exception as e:
                    print(f"Failed to generate TTS for {key}: {e}")
            
            # Load into pygame
            if os.path.exists(filename):
                try:
                    self.sounds[key] = pygame.mixer.Sound(filename)
                except pygame.error as e:
                    print(f"Could not load sound {filename}: {e}")

    def play(self, gesture):
        """ Plays the sound for the gesture if not on cooldown """
        current_time = time.time()
        if current_time - self.last_played > self.cooldown:
            if gesture in self.sounds:
                self.sounds[gesture].play()
                self.last_played = current_time
