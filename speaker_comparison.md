# Step 7: Speaker Comparison and Discussion

## Participants

Speaker A: Lab author.
Speaker B: Independent adult participant,
not an Ironhack course partner.

Both speakers read the same healthcare-oriented
script, with minor naturally occurring differences.

## Comparative Results

| Metric | Speaker A | Speaker B |
|---|---:|---:|
| Whisper WER | 0% | 0% |
| Google STT WER | 14.44% | 4.49% |
| Whisper Accuracy (1-WER) | 100% | 100% |
| Google Accuracy (1-WER) | 85.56% | 95.51% |

## Participant Discussion

The following responses are paraphrased from
the discussion with Speaker B.

1. Recognition performance:
   Speaker B was unsure why Google recognised
   his speech more accurately than Speaker A's.

2. Speaker characteristics:
   He agreed that accent, pronunciation,
   speaking speed and voice characteristics
   could influence speech recognition.

3. Medical terminology:
   He was not surprised by the recognition of
   medical terms, as he considered them
   established rather than unusual vocabulary.

4. Patient safety:
   He identified patient safety risks, including
   the possibility of inappropriate treatment
   decisions resulting from transcription errors.

5. Technology preference:
   He expressed a preference for Google
   Speech-to-Text because its performance was
   better for his recording than for Speaker A.

## Interpretation

Speaker B's subjective preference differs from
the overall measured benchmark, in which
Whisper achieved higher accuracy and shorter
execution times for both speakers.

Google's WER decreased by approximately
9.95 percentage points between the recordings.

The observed differences suggest that speaker
characteristics may influence recognition
performance. However, the specific causes
cannot be established from two recordings.

## Healthcare Implications

Speech recognition technologies should be
evaluated across diverse speakers, accents,
clinical vocabulary and recording conditions.

Human verification remains essential because
transcription errors may affect patient safety.

Vendor selection should combine objective
performance measurements, operational costs,
user preferences, clinical risk assessment,
and data protection requirements.

## Second-Round Review: 2 January 2027

### Updated Comparative Benchmark

Following blinded third-party ground-truth verification,
the saved transcription outputs were evaluated again
without additional API requests.

| Metric | Speaker A | Speaker B |
|---|---:|---:|
| Reference words | 90 | 89 |
| Recording duration (seconds) | 59.900000 | 50.0893125 |
| Whisper WER | 1.11% | 0.00% |
| Google STT V2 WER | 15.56% | 4.49% |
| Whisper execution time | 5.238 s | 6.729 s |
| Google execution time | 12.436 s | 11.667 s |

Google demonstrated an 11.06 percentage-point lower
WER for Speaker B than for Speaker A.

However, Whisper achieved lower WER for both speakers.

The original benchmark results remain preserved.

See [Ground Truth Verification](ground_truth_verification.md).

### Comparative Cost Analysis

| Provider | Speaker A | Speaker B | Total |
|---|---:|---:|---:|
| Whisper | $0.005990 | $0.005009 | $0.010999 |
| Google STT V2 | $0.015973 | $0.013357 | $0.029330 |

Speaker B's recording was approximately 16.38% shorter,
resulting in proportionally lower estimated costs
for both providers.

Under the historical pricing assumptions,
Whisper was 62.5% less expensive than Google STT V2.

These figures represent duration-proportional estimates,
not verified billing charges.

See [Cost Analysis](cost_analysis.md).

### Individual Participant Recommendations

#### Speaker A - Student

Speaker A recommends prioritising Whisper's performance
profile for further evaluation based on its lower
measured WER, faster execution and lower estimated cost.

Supported model alternatives should also be benchmarked
before considering production deployment.

#### Speaker B - Independent Participant

Speaker B expresses a preference for Google Cloud
Speech-to-Text V2 (Long), based on the results
obtained for his own recording.

This represents a subjective participant preference,
not a conclusion that Google outperformed Whisper.

### Joint Healthcare Recommendation

Both participants agreed that:

- Human verification of clinical transcriptions
  remains essential.
- Further testing with different accents, medical
  terminology and recording conditions is necessary.
- Patient safety must be prioritised.
- Data protection must be assessed before implementation.
- Healthcare interoperability must be evaluated.

Although the participants expressed different provider
preferences, they agreed on these shared requirements
for responsible healthcare AI implementation.

### Collaboration Limitation

Speaker B participated independently and is not an
Ironhack course partner.

The participant comparison and joint recommendation
are genuine, but the official course-partner
requirement remains unresolved.

The findings are limited to two speakers and cannot
establish general superiority across healthcare
environments.

No real patient data was used.
No additional paid API calls were required.
