from unittest.mock import Mock
import wave
import pytest

from google.cloud.speech_v2.types import cloud_speech

from google_transcription import (
    transcribe_audio,
    build_request,
    extract_text,
)


def create_audio(path, seconds):
    with wave.open(str(path), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16000)
        wav.writeframes(b"\x00\x00" * 16000 * seconds)


def test_google_api_request(tmp_path):
    audio = tmp_path / "test.wav"
    create_audio(audio, 1)

    client = Mock()

    client.recognize.return_value = (
        cloud_speech.RecognizeResponse(
            results=[{
                "alternatives": [{
                    "transcript": "Test transcription"
                }]
            }]
        )
    )

    result = transcribe_audio(
        client, audio, "test-project"
    )

    client.recognize.assert_called_once()

    params = client.recognize.call_args.kwargs
    request = params["request"]

    assert request.config.model == "long"
    assert list(request.config.language_codes) == ["en-US"]
    assert request.content == audio.read_bytes()
    assert request.recognizer == (
        "projects/test-project/locations/global/recognizers/_"
    )
    assert params["retry"] is None
    assert params["timeout"] == 120
    assert extract_text(result) == "Test transcription"


def test_audio_duration_limit(tmp_path):
    audio = tmp_path / "long.wav"
    create_audio(audio, 61)

    with pytest.raises(ValueError):
        build_request(audio, "test-project")


def test_empty_google_response():
    response = cloud_speech.RecognizeResponse()

    with pytest.raises(ValueError):
        extract_text(response)
