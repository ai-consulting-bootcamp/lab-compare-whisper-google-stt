# Comparative Benchmarking of AI Speech-to-Text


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

## Healthcare Applications

Author: Isata Dionne Koroma
Date: 1 January 2027
Ironhack AI Consulting & Integration
Lab M1.08

## 1. Objective and Methodology

Evaluate OpenAI whisper-1 and Google Cloud
Speech-to-Text V2 (long model) using two speakers
reading the same healthcare-oriented script.

Each speaker's recording was converted into
16 kHz, mono, 16-bit PCM WAV. Both providers
received the identical audio file per speaker.

Human-verified reference transcripts were compared
with API-generated transcripts using JiWER.
Case, punctuation and selected British-American
spelling differences were normalised consistently.

## 2. Measured Results

| Metric | A Whisper | A Google | B Whisper | B Google |
|---|---:|---:|---:|---:|
| Reference words | 90 | 90 | 89 | 89 |
| Substitutions | 0 | 9 | 0 | 2 |
| Insertions | 0 | 4 | 0 | 2 |
| Deletions | 0 | 0 | 0 | 0 |
| WER | 0% | 14.44% | 0% | 4.49% |
| Accuracy (1-WER) | 100% | 85.56% | 100% | 95.51% |
| Execution time (s) | 5.238 | 12.436 | 6.729 | 11.667 |

Combined WER:
- Whisper: 0/179 = 0%
- Google: 17/179 = 9.50%

Mean end-to-end execution time:
- Whisper: 5.98 seconds
- Google: 12.05 seconds

All 11 automated tests passed. These tests are
separate from the four actual API measurements.

## 3. Speaker Variability and Error Analysis

Whisper achieved zero normalised word errors
for both speakers.

Google achieved a lower WER for Speaker B than
Speaker A, demonstrating observed variability
in recognition performance.

A clinically relevant substitution was Google's
recognition of "anesthesia" as "institution"
for Speaker A.

Speaker A said "technology" instead of
"terminology". Speaker B said "in hospital"
instead of "in a hospital". Reference transcripts
reflect actual speech rather than intended wording.

## 4. Cost and Scalability

Whisper: $0.006 per audio minute.
Google STT V2: $0.016 per audio minute.

Estimated cost for 100 hours:
- Whisper: $36
- Google: $96

Whisper is 62.5% cheaper at these standard rates.

See [Cost Analysis](cost_analysis.md) for details
and official pricing sources.

## 5. Recommendation and Limitations

Whisper performed better in this limited benchmark
regarding accuracy, execution time and estimated
API cost.

However, whisper-1 is listed as deprecated.
Supported alternatives should be benchmarked before
long-term production deployment.

Limitations include two speakers, one recorded run
per provider per speaker, possible reference
verification bias, and different language settings.
Speaker A's reference was initially based on
Whisper output, and Speaker B's reference was
corrected after reviewing the audio and Whisper
output.

Execution times include local program startup,
network communication and API processing.
They are not isolated model inference times.

No real patient data was used. This experiment
does not establish clinical deployment readiness.

Healthcare implementation requires larger and more
diverse validation samples, clinical terminology
evaluation, data protection, interoperability,
human verification and ongoing quality monitoring.
