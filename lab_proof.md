# Lab Proof - M1.08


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


Author: Isata Dionne Koroma
Date: 1 January 2027

## 1. Lab Goal and Artefacts

Compare OpenAI Whisper and Google Speech-to-Text
using two speakers and human-verified references.

Implemented:
- whisper_transcription.py
- google_transcription.py
- calculate_wer.py
- Automated tests in tests/

## 2. Input, Run and Evidence

Input: audio/speaker_b_final.wav

Actual API run:

    python google_transcription.py \
      --input audio/speaker_b_final.wav \
      --project ironhack-stt-evaluation \
      --output-dir outputs \
      --prefix speaker_b_google

Evidence:
- [Google transcription](outputs/speaker_b_google_transcription.txt)
- [WER results](outputs/speaker_b_google_wer.json)
- [Human reference](ground_truth/speaker_b.txt)

Measured WER: 4.49%.
Execution time: 11.667 seconds.

Test command:

    python -m pytest -q

Observed result: 11 tests passed.

The API measurements are real. Automated API
request tests use mocked responses.

## 3. Final Output

- [Evaluation report](evaluation_report.md)
- [Cost analysis](cost_analysis.md)
- [Speaker comparison](speaker_comparison.md)
- [Learning reflection](reflection.md)

Combined WER:
- Whisper: 0%
- Google STT: 9.50%

## 4. Failure and Limitations

Google Cloud authentication initially failed
because the required OAuth permission was not
granted. Reauthorisation resolved the issue.

Only two speakers were evaluated. Reference
verification bias, language setting differences
and single execution measurements limit
generalisability.

Speaker B was an independent participant,
not an Ironhack course partner.

## 5. Reusable Rule

Verify the environment and protect credentials
before installing dependencies or calling APIs.

Use identical input files for competing services,
verify input fingerprints, independently check
ground truth, apply consistent normalisation
and document measured results and limitations.

## 6. Additional Evidence - Second-Round Review

Review date: 2 January 2027

### Actual Whisper API Execution

The following command was executed on 1 January 2027
for Speaker B and documented in the original terminal
screenshot.

```bash
time python whisper_transcription.py \
  --input audio/speaker_b_final.wav \
  --output-dir outputs \
  --prefix speaker_b_whisper
```

Model: whisper-1
Language: en

Measured end-to-end execution time: 6.729 seconds.

Input: audio/speaker_b_final.wav (private local file).

Generated outputs:

- [Whisper transcription](outputs/speaker_b_whisper_transcription.txt)
- [Sanitised API response](outputs/speaker_b_whisper_response_sanitised.json)
- [WER results](outputs/speaker_b_whisper_wer.json)
- [Ground truth](ground_truth/speaker_b.txt)

Measured WER: 0%.
Reference words: 89.

### Speaker A - Additional Actual Run Evidence

Input: audio/speaker_a_final.wav (private local file).

Measured end-to-end execution time: 5.238 seconds.

- [Whisper transcription](outputs/speaker_a_whisper_transcription.txt)
- [Sanitised API response](outputs/speaker_a_whisper_response_sanitised.json)
- [WER results](outputs/speaker_a_whisper_wer.json)
- [Ground truth](ground_truth/speaker_a.txt)

Measured WER: 0%.
Reference words: 90.

The exact historical command for Speaker A was not
recovered from the available shell history.

### Evidence and Provenance

- [Benchmark metadata](outputs/benchmark_metadata.json)
- [Recording quality assurance log](recording_quality_log.md)

These are actual API-run results, not mocked responses.
Automated mocked API tests are separate from the
measured benchmark evidence.

No additional API requests were made for this review.
