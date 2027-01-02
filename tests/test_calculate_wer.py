import pytest
from calculate_wer import calculate_wer


@pytest.mark.parametrize(
    "reference,hypothesis,wer",
    [
        ("this is a test", "this is a test", 0.0),
        ("this is a test", "this is test", 0.25),
        ("this is a test", "this is a book", 0.25),
        ("this is a test", "this is a good test", 0.25),
        ("Orthopaedic surgery.", "orthopedic surgery", 0.0),
    ]
)
def test_wer(reference, hypothesis, wer):
    result = calculate_wer(reference, hypothesis)
    assert result["wer"] == pytest.approx(wer)
