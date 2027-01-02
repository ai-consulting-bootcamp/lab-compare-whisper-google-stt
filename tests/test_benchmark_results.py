import json
from pathlib import Path

import pytest

from calculate_wer import calculate_wer


ROOT = Path(__file__).resolve().parents[1]

METRIC_KEYS = (
    "wer",
    "wer_percentage",
    "substitutions",
    "insertions",
    "deletions",
    "hits",
    "reference_words",
    "hypothesis_words",
)

EXPECTED = [
    ("a", "whisper", 90, 0, 1),
    ("a", "google", 90, 13, 14),
    ("b", "whisper", 89, 0, 0),
    ("b", "google", 89, 4, 4),
]


def read_json(path):
    return json.loads((ROOT / path).read_text())


def error_count(result):
    return (
        result["substitutions"]
        + result["insertions"]
        + result["deletions"]
    )


def compare_metrics(actual, saved):
    for key in METRIC_KEYS:
        assert actual[key] == pytest.approx(saved[key])


@pytest.mark.parametrize(
    "speaker,provider,words,old_errors,new_errors",
    EXPECTED,
)
def test_saved_benchmark_results(
    speaker, provider, words, old_errors, new_errors
):
    original = (
        ROOT / f"ground_truth/speaker_{speaker}.txt"
    ).read_text()

    independent = (
        ROOT / "ground_truth/independent_review"
        / f"speaker_{speaker}.txt"
    ).read_text()

    prefix = f"outputs/speaker_{speaker}_{provider}"

    transcript = (
        ROOT / f"{prefix}_transcription.txt"
    ).read_text()

    old = calculate_wer(original, transcript)
    new = calculate_wer(independent, transcript)

    saved = read_json(f"{prefix}_wer.json")
    compare_metrics(old, saved)

    review = read_json(
        "outputs/independent_reference_evaluation.json"
    )

    matching = [
        run for run in review["runs"]
        if run["speaker"] == speaker
        and run["provider"] == provider
    ]

    assert len(matching) == 1

    compare_metrics(old, matching[0]["original_metrics"])
    compare_metrics(new, matching[0]["third_party_metrics"])

    assert old["reference_words"] == words
    assert new["reference_words"] == words
    assert error_count(old) == old_errors
    assert error_count(new) == new_errors


@pytest.mark.parametrize(
    "speaker,expected_errors",
    [("a", 1), ("b", 0)],
)
def test_reference_agreement(speaker, expected_errors):
    original = (
        ROOT / f"ground_truth/speaker_{speaker}.txt"
    ).read_text()

    independent = (
        ROOT / "ground_truth/independent_review"
        / f"speaker_{speaker}.txt"
    ).read_text()

    actual = calculate_wer(original, independent)

    review = read_json(
        "outputs/independent_reference_evaluation.json"
    )

    compare_metrics(
        actual, review["reference_agreement"][speaker]
    )

    assert error_count(actual) == expected_errors


@pytest.mark.parametrize(
    "provider,old_errors,new_errors",
    [("whisper", 0, 1), ("google", 17, 18)],
)
def test_combined_wer(provider, old_errors, new_errors):
    review = read_json(
        "outputs/independent_reference_evaluation.json"
    )

    runs = [
        run for run in review["runs"]
        if run["provider"] == provider
    ]

    assert len(runs) == 2

    for version, expected_errors in (
        ("original_metrics", old_errors),
        ("third_party_metrics", new_errors),
    ):
        total_words = sum(
            run[version]["reference_words"] for run in runs
        )

        total_errors = sum(
            error_count(run[version]) for run in runs
        )

        assert total_words == 179
        assert total_errors == expected_errors

        combined_wer = total_errors / total_words * 100
        assert combined_wer == pytest.approx(
            expected_errors / 179 * 100
        )
