# Whisper API — Evaluation Report

## 1. Accuracy Analysis

Whisper was tested using a 32.88-second synthetic English audio recording.

| Metric | Result |
|---|---:|
| Word Error Rate (WER) | 5.41% |
| Accuracy (1 − WER) | 94.59% |
| Correct words | 70 |
| Substitutions | 3 |
| Insertions | 0 |
| Deletions | 1 |
| Reference words | 74 |
| Hypothesis words | 73 |

The transcription was very close to the human-verified reference text. The errors mainly involved spelling and word-format differences.

## 2. Cost Analysis

Whisper API (`whisper-1`) pricing: **$0.006 per minute**.

| Audio volume | Estimated cost |
|---|---:|
| 32.88 seconds (test recording) | $0.00329 |
| 1 hour | $0.36 |
| 100 minutes | $0.60 |
| 1,000 minutes | $6.00 |
| 10,000 minutes | $60.00 |

The estimates are based on published per-minute pricing. No separate free transcription allowance or volume discount is included in this calculation.

## 3. Performance Insights

- Whisper produced a highly accurate transcription of the test recording.
- It handled the English speech and sentence structure well.
- The evaluation was based on a short, clear synthetic recording.
- Performance with accents, background noise and longer recordings was not tested.

## 4. Recommendations

Whisper is a cost-effective option for automated speech transcription, particularly for clear audio and larger volumes.

I would recommend considering it for a pilot deployment, with human review for important or sensitive transcripts.

Further testing with real recordings, different accents and background noise would be necessary before wider deployment.

## 5. Limitations

The audio was generated using macOS `say` rather than recorded in my own voice. This differs from the original exercise requirement and limits how representative the results are of real-world speech.

The evaluation covers Whisper only; comparison with Google Speech-to-Text and a partner's results has not yet been included.

**Conclusion:** Whisper achieved a WER of 5.41% at a very low estimated processing cost in this test. The results are promising, but further testing is needed before making a final deployment decision.