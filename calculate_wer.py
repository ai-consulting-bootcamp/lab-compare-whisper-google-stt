import argparse
import json
from pathlib import Path

import jiwer


def normalize(text):
    transformation = jiwer.Compose([
        jiwer.ToLowerCase(),
        jiwer.RemovePunctuation(),
        jiwer.RemoveMultipleSpaces(),
        jiwer.Strip()
    ])

    cleaned = transformation(" ".join(text.split()))

    # Treat equivalent British and American spellings equally.
    equivalents = {
        "orthopaedic": "orthopedic",
        "anaesthesia": "anesthesia",
        "organisations": "organizations"
    }

    return " ".join(
        equivalents.get(word, word)
        for word in cleaned.split()
    )


def calculate_wer(reference, hypothesis):
    reference_clean = normalize(reference)
    hypothesis_clean = normalize(hypothesis)

    if not reference_clean:
        raise ValueError("Ground truth is empty.")

    if not hypothesis_clean:
        raise ValueError("Transcription is empty.")

    result = jiwer.process_words(
        reference_clean,
        hypothesis_clean
    )

    return {
        "wer": result.wer,
        "wer_percentage": result.wer * 100,
        "accuracy": 1 - result.wer,
        "accuracy_percentage": (1 - result.wer) * 100,
        "substitutions": result.substitutions,
        "insertions": result.insertions,
        "deletions": result.deletions,
        "hits": result.hits,
        "reference_words": len(reference_clean.split()),
        "hypothesis_words": len(hypothesis_clean.split()),
        "alignment": jiwer.visualize_alignment(result)
    }


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate transcription accuracy"
    )

    parser.add_argument("--reference", type=Path, required=True)
    parser.add_argument("--hypothesis", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)

    args = parser.parse_args()

    try:
        reference = args.reference.read_text(encoding="utf-8")
        hypothesis = args.hypothesis.read_text(encoding="utf-8")

        metrics = calculate_wer(reference, hypothesis)

        args.output.parent.mkdir(parents=True, exist_ok=True)

        with args.output.open("x", encoding="utf-8") as file:
            json.dump(metrics, file, indent=2)

        print(json.dumps(metrics, indent=2))
        print(f"WER results saved: {args.output}")

    except (ValueError, OSError) as error:
        raise SystemExit(f"Evaluation failed: {error}")


if __name__ == "__main__":
    main()
