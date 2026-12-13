
import os
from pathlib import Path
from openai import OpenAI

folder = Path(__file__).parent
audio_file = folder / "synthetic_speech.wav"

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

with open(audio_file, "rb") as audio:
    transcription = client.audio.transcriptions.create(
        model="whisper-1",
        file=audio,
        response_format="text"
    )

output_file = folder / "whisper_transcription.txt"
output_file.write_text(str(transcription), encoding="utf-8")

print("Whisper transcription completed.")
print("\nTranscription:")
print(transcription)
print(f"\nSaved to: {output_file}")
