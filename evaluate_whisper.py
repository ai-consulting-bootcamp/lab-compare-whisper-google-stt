
from pathlib import Path
import json
import re
import string
from jiwer import process_words

folder = Path(__file__).parent

ground_truth = (folder / "ground_truth.txt").read_text(encoding="utf-8")
transcription = (folder / "whisper_transcription.txt").read_text(encoding="utf-8")


def normalize_text(text):
    text = text.lower()
    text = text.translate(str.maketrans("", "", string.punctuation))
    text = re.sub(r"\s+", " ", text).strip()
    return text


reference = normalize_text(ground_truth)
hypothesis = normalize_text(transcription)

result = process_words(reference, hypothesis)

wer_results = {
    "wer": result.wer,
    "accuracy": 1 - result.wer,
    "substitutions": result.substitutions,
    "insertions": result.insertions,
    "deletions": result.deletions,
    "hits": result.hits,
    "reference_words": len(reference.split()),
    "hypothesis_words": len(hypothesis.split())
}

print("\nEVALUATING WHISPER ACCURACY")
print("=" * 50)

print(f"\nWord Error Rate (WER): {wer_results['wer']:.4f} ({wer_results['wer']*100:.2f}%)")
print(f"Accuracy (1 - WER): {wer_results['accuracy']:.4f} ({wer_results['accuracy']*100:.2f}%)")

print("\nError Breakdown:")
print(f"  Substitutions: {wer_results['substitutions']}")
print(f"  Insertions: {wer_results['insertions']}")
print(f"  Deletions: {wer_results['deletions']}")
print(f"  Correct words: {wer_results['hits']}")

print("\nWord Counts:")
print(f"  Reference words: {wer_results['reference_words']}")
print(f"  Hypothesis words: {wer_results['hypothesis_words']}")

output_file = folder / "wer_results.json"
output_file.write_text(json.dumps(wer_results, indent=2), encoding="utf-8")

print("\nWER evaluation saved to wer_results.json")
