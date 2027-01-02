# Speech-to-Text Benchmark: Executive Report

**Author:** Isata Dionne Koroma
**Lab:** M1.08 | **Updated:** 2 January 2027
**Focus:** Healthcare AI Consulting

## Objective and Method

Compare OpenAI whisper-1 and Google Cloud Speech-to-Text
V2 (long) using two healthcare-related speech recordings
and four actual API runs. Identical audio files were
used per speaker. WER was recalculated against blinded
third-party reference transcriptions using JiWER.

## Key Findings

| Metric | Whisper | Google STT |
|---|---:|---:|
| Speaker A WER | 1.11% | 15.56% |
| Speaker B WER | 0% | 4.49% |
| Combined WER | 0.56% | 10.06% |
| Combined accuracy (1-WER) | 99.44% | 89.94% |
| Mean execution time | 5.98 s | 12.05 s |
| Estimated experiment cost | $0.0110 | $0.0293 |

Whisper performed better across the measured
accuracy, execution time and estimated API cost.

Reference verification changed the combined WER
from 0% to 0.56% for Whisper and from 9.50% to
10.06% for Google.

## Healthcare Recommendation

Prioritise Whisper's performance profile for
further evaluation, benchmark supported alternatives,
and require human verification of clinical
transcriptions. Assess terminology accuracy,
patient safety, privacy and interoperability
before deployment.

## Limitations

Two speakers, single-run timings, different language
settings and no independent adjudication beyond the
third-party review limit generalisability.
Speaker B was not a course partner.
Costs use historical standard-rate assumptions,
not actual invoices. No real patient data was used.

## Supporting Evidence

[Detailed report](evaluation_report.md) |
[Ground truth verification](ground_truth_verification.md) |
[Cost analysis](cost_analysis.md) |
[Recording QA](recording_quality_log.md) |
[Lab proof](lab_proof.md)
