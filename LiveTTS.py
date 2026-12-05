import time
import clypso_chat
from pocket_tts import TTSModel
import sounddevice
import numpy

print("Loading TTS model...")

tts_model = TTSModel.load_model()
voice_state = tts_model.get_state_for_audio_prompt("alba")

print("Loaded TTS model\n")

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
    print(streams + "\n")

    print("Starting Loop\n")
    while True:
        time.sleep(5)
        for s in streams:
            for author, text, ts in hub.drain(s):
                print(f"{author} says {text}")
                
                audio_tensor = tts_model.generate_audio(voice_state, f"{author} says {text}")
                audio_numpy = audio_tensor.numpy()
                sounddevice.play(audio_numpy, samplerate=tts_model.sample_rate)
                sounddevice.wait()
