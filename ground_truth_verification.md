# Ground Truth Verification

Author: Isata Dionne Koroma
Lab: M1.08 - Speech-to-Text Evaluation
Review date: 2 January 2027

## 1. Objective

Reduce potential reference verification bias identified
during the automated lab review.

## 2. Independent Verification Method

A third-party reviewer listened to both original
benchmark recordings and independently transcribed
what was spoken.

The reviewer had not seen the intended reading script,
Whisper transcription or Google transcription
before completing the assessment.

The original references and third-party transcriptions
were preserved separately.

## 3. Observed Speaker Deviations

- Speaker A said "medical technology" instead of
  "medical terminology".
- Speaker B said "in hospital" instead of
  "in a hospital".

These represent deviations from the intended script,
not necessarily speech recognition errors.

## 4. Reference Agreement

| Metric | Speaker A | Speaker B |
|---|---:|---:|
| Reference words | 90 | 89 |
| Word substitutions | 1 | 0 |
| Reference disagreement | 1.11% | 0% |

The original Speaker A reference contained "can have",
whereas the independent transcription contained
"could have".

The student ultimately confirmed the third-party
transcription as matching the recording.

The third-party references are therefore adopted
for the updated benchmark evaluation.

## 5. Updated Benchmark Results

| Benchmark | Original WER | Updated WER |
|---|---:|---:|
| Speaker A - Whisper | 0% | 1.11% |
| Speaker A - Google | 14.44% | 15.56% |
| Speaker B - Whisper | 0% | 0% |
| Speaker B - Google | 4.49% | 4.49% |
| Combined Whisper | 0% | 0.56% |
| Combined Google | 9.50% | 10.06% |

Combined WER is calculated using the total number of
errors divided by 179 reference words.

- Whisper: 1 / 179 = 0.56%.
- Google: 18 / 179 = 10.06%.

## 6. Supporting Evidence

- [Original Speaker A reference](ground_truth/speaker_a.txt)
- [Original Speaker B reference](ground_truth/speaker_b.txt)
- [Independent Speaker A reference](ground_truth/independent_review/speaker_a.txt)
- [Independent Speaker B reference](ground_truth/independent_review/speaker_b.txt)
- [Reference evaluation results](outputs/independent_reference_evaluation.json)
- [Recording QA log](recording_quality_log.md)
- [Original benchmark metadata](outputs/benchmark_metadata.json)

## 7. Conclusion and Limitations

Blinded third-party transcription reduces potential
reference verification bias.

The updated results show that reference selection
affects measured transcription accuracy.

Whisper continues to demonstrate lower WER than
Google STT in this limited benchmark.

The findings are restricted to two speakers and
one additional human transcriber.

Final reference selection involved the student and
was not independently adjudicated by another reviewer.

The original benchmark results remain preserved.

No additional API calls were required.

Private voice recordings remain excluded from Git.
No real patient data was used.
