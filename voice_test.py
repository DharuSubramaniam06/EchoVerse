import pyttsx3

# Initialize
engine = pyttsx3.init()

# List available voices
voices = engine.getProperty('voices')
for i, voice in enumerate(voices):
    print(f"Voice {i}: {voice.name} ({voice.id})")

# Pick a voice (try changing the index)
engine.setProperty('voice', voices[0].id)  # voices[1] may be female/male depending on system
engine.setProperty('rate', 150)            # speed (words per minute)
engine.setProperty('volume', 0.9)          # loudness (0.0 to 1.0)

# Speak and save
text = "Hello, this is a suspenseful tone test generated with pyttsx3."
engine.say(text)
engine.save_to_file(text, "output.mp3")

# Run
engine.runAndWait()
