
import subprocess
from pathlib import Path

text = """
Technology is changing the way people work and communicate.
Artificial intelligence can help businesses save time, organise
information and make better decisions. However, technology alone
does not guarantee good results. People still need to check
information, ask the right questions and use their judgement.
In my opinion, the best results come when people and technology
work together. This allows teams to focus less on repetitive
tasks and more on problem solving, creativity and collaboration.
"""

folder = Path(__file__).parent
aiff_file = folder / "synthetic_speech.aiff"
wav_file = folder / "synthetic_speech.wav"
text_file = folder / "synthetic_speech_text.txt"

text_file.write_text(text.strip(), encoding="utf-8")

subprocess.run(
    ["say", "-r", "150", "-o", str(aiff_file), text],
    check=True
)

subprocess.run(
    ["afconvert", "-f", "WAVE", "-d", "LEI16", str(aiff_file), str(wav_file)],
    check=True
)

print("Synthetic audio created successfully.")
print(f"Audio file: {wav_file}")
print(f"Transcript: {text_file}")

