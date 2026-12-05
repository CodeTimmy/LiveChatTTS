import time
import clypso_chat
from gtts import gTTS
from playsound import playsound
import os

streams = []

with clypso_chat.Hub() as hub:

    print("Reading channels.txt...")
    
    with open("channels.txt", "r", encoding="utf-8") as f:
        lines = f.read().splitlines()
        # twitch stream: "twitch:jynxzi"
        # yt stream: "youtube:@LofiGirl"
    for p in lines:
        if not p.startswith("#"):
            streams.append(hub.join(p))
    print("Read channels.txt:")
    print(streams, "\n")

    print("Starting Loop\n")
    while True:
        time.sleep(5)
        for s in streams:
            for author, text, ts in hub.drain(s):
                print(f"{author} says {text}")
                gTTS(text=f"{author} says {text}", lang="en").save("generated.mp3")
                playsound("generated.mp3")
                os.remove("generated.mp3")
