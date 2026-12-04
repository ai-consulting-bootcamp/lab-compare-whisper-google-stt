
# Lab Proof | Compare Whisper vs Google STT Extra

**Author:** Ha Son Phuong
**Date:** December 4, 2026
**Status:** Individual evaluation completed.
Google STT and partner comparison pending.

## 1. Lab Goal and Implementation

The goal of this lab was to evaluate speech-to-text
technology based on transcription accuracy, processing
speed and operational costs.

I recorded my own audio sample and implemented a
transcription and evaluation workflow using Python,
OpenAI Whisper and jiwer.

The complete implementation is available in:

[whisper_google_comparison.ipynb](./whisper_google_comparison.ipynb)

### Workflow

Audio recording → Whisper transcription →
Ground truth → WER calculation →
Cost analysis → Evaluation report

## 2. Input, Execution and Evidence

### Audio Recording

I recorded a 45-second English audio sample about
my learning experience at Ironhack.

- Audio format: WAV
- Duration: 45 seconds
- Sample rate: 16,000 Hz
- Channels: 1 (Mono)
- Recording library: sounddevice

[Original audio recording](./audio/my_recording.wav)

![Audio recording](./screenshot_1.png)

### Whisper Transcription

I used the whisper-1 model with English as the
specified language and without a guiding prompt.

The transcription request took 5.01 seconds.

[Whisper transcription](./output/whisper_transcription.txt)

![Whisper transcription](./screenshot_2.png)

### Ground Truth

I used a prepared script for the audio recording
and saved it as the reference transcript.

The reference represents the text I intended to
read exactly during the recording.

[Ground truth transcription](./output/ground_truth.txt)

![Ground truth](./screenshot_3.png)

### Word Error Rate

I used jiwer to compare the Whisper transcription
with the ground truth.

Before calculating WER, I normalized both texts
by converting them to lowercase, removing
punctuation and standardizing whitespace.

| Metric | Result |
|---|---:|
| Reference words | 102 |
| Transcribed words | 102 |
| Correct words | 94 |
| Substitutions | 8 |
| Insertions | 0 |
| Deletions | 0 |
| Word Error Rate | 7.84% |
| Accuracy (1 - WER) | 92.16% |

WER = (8 + 0 + 0) / 102 = 7.84%

[WER results](./output/whisper_wer_results.json)

![WER evaluation](./screenshot_4.png)

Whisper recognized most of the words correctly.
All eight recorded errors were substitutions.

For example, "speech recognition" was recognized
as "speak recognition".

## 3. Cost Analysis

The Whisper API price used for this evaluation
was $0.006 per minute of audio.

The estimated cost of my 45-second recording
was $0.0045.

| Monthly audio hours | Monthly cost | Annual cost |
|---|---:|---:|
| 1 | $0.36 | $4.32 |
| 10 | $3.60 | $43.20 |
| 50 | $18.00 | $216.00 |
| 100 | $36.00 | $432.00 |
| 500 | $180.00 | $2,160.00 |
| 1,000 | $360.00 | $4,320.00 |

![Cost analysis table](./screenshot_5.png)

![Cost visualization](./output/cost_analysis.png)

[Cost analysis CSV](./output/cost_analysis.csv)

Pricing source:
https://developers.openai.com/api/docs/models/whisper-1

These estimates exclude infrastructure, storage,
implementation and human quality assurance costs.

## 4. Google STT Comparison

Google Speech-to-Text has not yet been tested
because Google Cloud credentials were not provided.

| Metric | Whisper | Google STT |
|---|---:|---:|
| Audio duration | 45 seconds | Pending |
| Processing time | 5.01 seconds | Pending |
| WER | 7.84% | Pending |
| Accuracy (1 - WER) | 92.16% | Pending |
| Substitutions | 8 | Pending |
| Insertions | 0 | Pending |
| Deletions | 0 | Pending |
| Estimated API cost | $0.0045 | Pending |

The comparison will use the same audio file,
reference transcript and text normalization rules.

## 5. Partner Comparison

Pending results from another student.

The comparison will focus on:

- Word Error Rate
- Types of transcription errors
- Processing speed
- Audio quality
- Speaking style and accent
- Cost differences
- Business recommendations

## 6. Final Output

The individual evaluation results and recommendations
are documented in:

[Evaluation Report](./evaluation_report.md)

Supporting files:

- [Implementation notebook](./whisper_google_comparison.ipynb)
- [Audio recording](./audio/my_recording.wav)
- [Ground truth](./output/ground_truth.txt)
- [Whisper transcription](./output/whisper_transcription.txt)
- [WER results](./output/whisper_wer_results.json)
- [Cost analysis](./output/cost_analysis.csv)
- [Cost visualization](./output/cost_analysis.png)

## 7. Failures and Limitations

### Library Compatibility

The lab's example uses jiwer.compute_measures(),
which is not available in jiwer version 4.0.0.

I adapted the implementation to use
jiwer.process_words() instead.

### Limited Evaluation Sample

The current evaluation uses one speaker and
one 45-second recording.

The result is not sufficient to determine overall
performance across different speakers, accents,
languages or recording environments.

The WER calculation also depends on the reference
accurately representing the recorded speech.

### Google Cloud Access

I did not have Google Cloud credentials to
complete the second transcription.

Therefore, I cannot yet determine which service
provides better accuracy, speed or cost efficiency.

## 8. Business Recommendations

Whisper showed promising results in terms of
transcription accuracy, processing speed and cost
for this particular audio sample.

However, I would recommend further pilot testing
before deploying it in a production environment.

Important transcripts should be reviewed by humans,
especially when they contain financial information,
technical terminology or sensitive business data.

Companies should also consider data privacy,
model availability and long-term maintenance costs.

## 9. Reusable Rule and Reflection

When evaluating AI services, I will use the same
input data, reference data and evaluation metrics
for each service.

I will measure accuracy, processing speed and cost
rather than relying only on personal impressions.

I learned that a successful API response does not
necessarily mean that the output is accurate.

For AI consulting, recommendations should be based
on measurable evidence, business requirements
and clearly documented limitations.
