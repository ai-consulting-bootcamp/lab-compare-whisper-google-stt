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
