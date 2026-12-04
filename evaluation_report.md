
# Whisper STT Evaluation Report

**Author:** Ha Son Phuong
**Date:** December 4, 2026
**Model:** Whisper-1

## 1. Objective

The objective of this evaluation was to assess Whisper's
transcription accuracy, processing speed and operational
costs before recommending it for business applications.

## 2. Accuracy and Performance Analysis

I recorded a 45-second English audio sample about my
experience at the Ironhack AI Consulting and Integration
Bootcamp.

| Metric | Result |
|---|---:|
| Audio duration | 45 seconds |
| Processing time | 5.01 seconds |
| Reference words | 102 |
| Correct words | 94 |
| Word Error Rate | 7.84% |
| Accuracy (1 - WER) | 92.16% |
| Substitutions | 8 |
| Insertions | 0 |
| Deletions | 0 |

Whisper correctly recognized most of the spoken words,
including technical terminology such as Python,
machine learning and API integration.

All eight errors were substitutions. For example,
"speech recognition" was recognized as "speak recognition".

## 3. Cost Analysis

The Whisper API costs $0.006 per minute of audio.

| Monthly audio volume | Monthly cost | Annual cost |
|---|---:|---:|
| 10 hours | $3.60 | $43.20 |
| 100 hours | $36.00 | $432.00 |
| 500 hours | $180.00 | $2,160.00 |
| 1,000 hours | $360.00 | $4,320.00 |

The estimated cost of my test recording was $0.0045.

![Cost analysis](./output/cost_analysis.png)

These estimates exclude infrastructure, storage,
implementation and human quality assurance costs.

## 4. Performance Insights and Limitations

Whisper processed 45 seconds of audio in 5.01 seconds,
approximately nine times faster than the audio duration.

The transcription was largely understandable despite
some incorrect words.

However, this evaluation used only one speaker,
one short recording and a quiet environment.

Google Speech-to-Text has not yet been evaluated because
Google Cloud credentials were not available.

Therefore, the results cannot establish which service
is more accurate or cost-effective.

## 5. Business Recommendations

I would recommend further pilot testing before deploying
Whisper in a business environment.

The pilot should include different speakers, accents,
languages, background noise and longer meetings.

Human verification should remain part of the workflow
when processing important or sensitive information.

To reduce costs, companies should reuse existing
transcriptions, avoid duplicate API requests and
evaluate alternative transcription models.

A long-term deployment should also consider model
availability, data privacy and migration requirements.

## 6. Supporting Evidence

- [Audio recording](./audio/my_recording.wav)
- [Implementation notebook](./whisper_google_comparison.ipynb)
- [Ground truth](./output/ground_truth.txt)
- [Whisper transcription](./output/whisper_transcription.txt)
- [WER results](./output/whisper_wer_results.json)
- [Cost analysis CSV](./output/cost_analysis.csv)
- [Official pricing](https://developers.openai.com/api/docs/models/whisper-1)
