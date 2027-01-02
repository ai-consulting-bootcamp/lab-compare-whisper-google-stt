# Compare Whisper vs Google STT


## Second-Round Review Update - 2 January 2027

Following blinded third-party transcription and
ground-truth verification, the original saved
transcription outputs were re-evaluated.

| Combined WER | Original reference | Third-party reference |
|---|---:|---:|
| Whisper | 0.00% | 0.56% |
| Google STT V2 | 9.50% | 10.06% |

The original benchmark is preserved for traceability.
The revised findings are reported separately.

All 19 automated tests passed on Python 3.11.13.
The dependency compatibility check found no broken
requirements.

### Updated Supporting Documents

- [Executive Evaluation Report](executive_report.md)
- [Ground Truth Verification](ground_truth_verification.md)
- [Recording Quality Log](recording_quality_log.md)
- [Cost Analysis](cost_analysis.md)
- [Speaker Comparison](speaker_comparison.md)
- [Benchmark Regression Tests](tests/test_benchmark_results.py)
- [Updated Evaluation Data](outputs/independent_reference_evaluation.json)

No additional API calls were required for the review.
The official course-partner requirement remains outstanding.

---


This repository contains everything you need for this lab.

## Files

- [`instructions.md`](./instructions.md) — the lab instructions
- [`rubric.md`](./rubric.md) — how your submission is graded; this is what the AI reviewer checks your PR against

## How to complete this lab

1. **Fork** this repository.
2. Do the work described in `instructions.md`, committing to your fork.
3. Open a **pull request** back into this repository.
4. You'll receive **AI feedback** on your PR based on `rubric.md`. Address any blocking feedback and push updates to the same PR.

## Submission hygiene

- Keep this repository scoped to this lab only — no unrelated projects or personal files.
- Use clear, descriptive filenames.
- Remove secrets, API keys, and tokens before committing.

---

# Healthcare Speech-to-Text Benchmark

## Submission

Author: Isata Dionne Koroma

Ironhack AI Consulting & Integration - Lab M1.08

Start with the [Lab Proof](lab_proof.md).

## Project Objective

Compare OpenAI whisper-1 and Google Speech-to-Text
V2 (long model) using accuracy, execution time,
cost and speaker variability.

## Results

| Metric | Whisper | Google STT |
|---|---:|---:|
| Combined WER | 0% | 9.50% |
| Mean execution time | 5.98 s | 12.05 s |
| Standard cost/minute | $0.006 | $0.016 |

Results are based on two speakers and four actual
API runs. They do not establish clinical readiness.

## Project Documentation

- [Lab Proof](lab_proof.md)
- [Evaluation Report](evaluation_report.md)
- [Cost Analysis](cost_analysis.md)
- [Speaker Comparison](speaker_comparison.md)
- [Learning Reflection](reflection.md)
- [Benchmark Metadata](outputs/benchmark_metadata.json)

## Environment

Verified environment:
- macOS 13.7.8
- Intel x86_64
- Python 3.11.13
- Conda
- FFmpeg
- Pinned Python dependencies in requirements.txt

## Fresh Environment Setup

For reproduction on a new machine:

```bash
conda create -n stt-benchmark python=3.11.13
conda activate stt-benchmark
python -m pip install -r requirements.txt
python -m pip check
```

FFmpeg is required for audio preprocessing.
It was available in a separate Conda environment
named whisper-tools during the original experiment.

## Authentication

Copy .env.example to .env if it does not exist,
and configure your own OpenAI API key locally.

For Google Cloud, create a project, enable billing
and the Speech-to-Text API, install the Google
Cloud CLI and configure Application Default
Credentials using:

```bash
gcloud auth application-default login
gcloud auth application-default set-quota-project YOUR_PROJECT_ID
```

Never commit credentials.

## Audio Preparation

Use your own consenting speakers and non-sensitive
audio. Convert recordings to mono, 16 kHz, 16-bit
PCM WAV and verify their duration.

Example, with FFmpeg on PATH:

```bash
ffmpeg -n -i input.m4a -ac 1 -ar 16000 -c:a pcm_s16le input.wav
```

The current Google implementation accepts recordings
of no more than 60 seconds.

The original recordings are private and excluded
from Git. Their fingerprints and settings are
documented in benchmark_metadata.json.

## Running Transcription

Use a new output directory to avoid overwriting
the recorded benchmark evidence.

```bash
python whisper_transcription.py \
  --input input.wav \
  --output-dir new_outputs \
  --prefix sample_whisper

python google_transcription.py \
  --input input.wav \
  --project YOUR_PROJECT_ID \
  --output-dir new_outputs \
  --prefix sample_google
```

These commands make billable API requests.

## Reproducing WER Without API Calls

The supplied transcripts and references allow
the measured WER to be independently recalculated.

```bash
RECHECK_DIR=$(mktemp -d)

python calculate_wer.py \
  --reference ground_truth/speaker_b.txt \
  --hypothesis outputs/speaker_b_google_transcription.txt \
  --output "$RECHECK_DIR/speaker_b_google_wer.json"
```

Expected WER: approximately 4.49%.

## Automated Testing

```bash
python -m pytest -q
```

Observed result: 11 tests passed.

Tests include mocked API requests, input validation,
response validation and known WER examples.

Mocked tests are distinct from actual API results.

## Privacy and Limitations

No real patient data was used.

Private recordings, credentials and local editor
settings are excluded from Git.

The benchmark is limited by its small sample size,
reference verification bias, language setting
differences and single-run timing measurements.

The whisper-1 model is listed as deprecated.
Supported alternatives require further evaluation
before production deployment.
