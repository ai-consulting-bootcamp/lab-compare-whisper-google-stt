from unittest.mock import Mock
import wave
import pytest

from whisper_transcription import (
    transcribe_audio,
    validate_audio,
    validate_response,
)


def test_api_request(tmp_path):
    audio = tmp_path / "test.wav"

    with wave.open(str(audio), "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(16000)
        wav.writeframes(b"\x00\x00" * 16000)

    client = Mock()
    client.audio.transcriptions.create.return_value.text = (
        "Test transcription"
    )

    validate_audio(audio)
    result = transcribe_audio(client, audio)

    request = client.audio.transcriptions.create
    request.assert_called_once()

    params = request.call_args.kwargs

    assert params["model"] == "whisper-1"
    assert params["language"] == "en"
    assert params["response_format"] == "json"
    assert params["file"].name == str(audio)
    assert validate_response(result) == "Test transcription"


def test_invalid_audio(tmp_path):
    audio = tmp_path / "invalid.wav"
    audio.write_bytes(b"Invalid audio")

    with pytest.raises(ValueError):
        validate_audio(audio)


def test_empty_response():
    response = Mock(text="")

    with pytest.raises(ValueError):
        validate_response(response)
