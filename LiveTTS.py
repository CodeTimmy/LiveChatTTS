import time
import clypso_chat
from gtts import gTTS
from pygame import mixer
import os

streams = []

def load_config(path):
    config = {}

    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line or line.startswith("#"):
                continue

            if "=" not in line:
                continue

            key, value = line.split("=", 1)

            config[key.strip()] = value.strip()

    return config

config = load_config("config.txt")

with clypso_chat.Hub() as hub:

    print("Reading channels.txt...")
    
    with open("channels.txt", "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
        # twitch stream: "twitch:jynxzi"
        # yt stream: "youtube:@LofiGirl"
    for p in lines:
        if not p.startswith("#"):
            if ":" in line:
                streams.append(hub.join(p))
    print("Read channels.txt:")
    print(streams, "\n")
    
    print("Starting Loop\n")
    try:
        os.remove("generated.mp3")
    except:
        pass
    mixer.init()
    while True:
        time.sleep(3)
        for s in streams:
            for author, text, ts in hub.drain(s):
                print(f"{author} says {text}")
                gTTS(text=f"{author} says {text}", lang=f"{config.get('lang', 'en')}").save("generated.mp3")
                mixer.music.load("generated.mp3")
                mixer.music.play()
                while mixer.music.get_busy():
                    time.sleep(0.5)
                mixer.music.unload()
                os.remove("generated.mp3")
