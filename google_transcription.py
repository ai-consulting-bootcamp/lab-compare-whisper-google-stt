import argparse
import re
import wave
from pathlib import Path

from google.cloud import speech_v2
from google.cloud.speech_v2.types import cloud_speech
from google.api_core.exceptions import GoogleAPICallError
from google.auth.exceptions import GoogleAuthError

from whisper_transcription import validate_audio


def build_request(audio_path, project):
    validate_audio(audio_path)

    with wave.open(str(audio_path), "rb") as wav:
        duration = wav.getnframes() / wav.getframerate()

    if duration > 60:
        raise ValueError("Audio exceeds 60 seconds.")

    if audio_path.stat().st_size > 10_000_000:
        raise ValueError("Audio exceeds 10 MB.")

    config = cloud_speech.RecognitionConfig(
        auto_decoding_config=(
            cloud_speech.AutoDetectDecodingConfig()
        ),
        language_codes=["en-US"],
        model="long"
    )

    return cloud_speech.RecognizeRequest(
        recognizer=(
            f"projects/{project}/locations/global/recognizers/_"
        ),
        config=config,
        content=audio_path.read_bytes()
    )


def extract_text(response):
    text = " ".join(
        result.alternatives[0].transcript
        for result in response.results
        if result.alternatives
    ).strip()

    if not text:
        raise ValueError("Empty Google transcription.")

    return text


def transcribe_audio(client, audio_path, project):
    request = build_request(audio_path, project)

    return client.recognize(
        request=request,
        retry=None,
        timeout=120
    )


def main():
    parser = argparse.ArgumentParser(
        description="Google Speech-to-Text V2 transcription"
    )

    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--project", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--prefix", required=True)

    args = parser.parse_args()

    try:
        if not re.fullmatch(r"[A-Za-z0-9_-]+", args.prefix):
            raise ValueError("Invalid output prefix.")

        args.output_dir.mkdir(parents=True, exist_ok=True)

        response_path = (
            args.output_dir / f"{args.prefix}_response.json"
        )
        text_path = (
            args.output_dir / f"{args.prefix}_transcription.txt"
        )

        if response_path.exists() or text_path.exists():
            raise ValueError("Output already exists.")

        client = speech_v2.SpeechClient()

        response = transcribe_audio(
            client, args.input, args.project
        )

        text = extract_text(response)

        response_path.write_text(
            cloud_speech.RecognizeResponse.to_json(response),
            encoding="utf-8"
        )

        text_path.write_text(text, encoding="utf-8")

        print("Google transcription successful!")
        print(text)
        print(f"JSON saved: {response_path}")
        print(f"TXT saved: {text_path}")

    except (ValueError, OSError) as error:
        raise SystemExit(f"Error: {error}")

    except (GoogleAPICallError, GoogleAuthError) as error:
        raise SystemExit(
            f"Google API failed: {type(error).__name__}"
        )


if __name__ == "__main__":
    main()
