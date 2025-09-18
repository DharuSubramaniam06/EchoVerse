# tests/test_backend.py
from src.backend import mock_rewrite, synthesize_with_gtts

# Test 1: Rewriting text
sample = "The sun was setting over the horizon."
for tone in ["Neutral", "Inspiring", "Suspenseful"]:
    print(f"\nTone: {tone}")
    print(mock_rewrite(sample, tone))

# Test 2: Audio generation
print("\nGenerating demo audio file...")
audio = synthesize_with_gtts("Hello from EchoVerse! This is a test narration.")
with open("demo_output.mp3", "wb") as f:
    f.write(audio)
print("Audio saved as demo_output.mp3 ✅")
