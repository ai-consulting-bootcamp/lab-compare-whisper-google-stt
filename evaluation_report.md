# Whisper vs Google Speech-to-Text: Evaluation Report

**Client question:** Is Whisper accurate and cheap enough to transcribe hundreds of hours of meeting recordings a month?
**Test date:** 4 December 2026. **Audio:** [`my_audio.wav`](./my_audio.wav), 41 seconds, one speaker (Armand), read story, quiet room, 16 kHz mono.

## 1. Accuracy analysis

Both services got the same file with English as the language. WER was calculated with `jiwer` against a human-verified ground truth ([`transcripts/ground_truth.txt`](./transcripts/ground_truth.txt)). Before scoring, both texts were cleaned the same way: lowercase, no punctuation, digits as words, US spelling.

| Service | WER | Substitutions | Deletions | Insertions | Time |
|---|---|---|---|---|---|
| Whisper (`whisper-1`) | 5.7% | 0 | 6 | 0 | 3.4 s |
| Google (free web speech API) | 4.7% | 5 | 0 | 0 | 6.0 s |

**What the errors were:**
- **Whisper.** All 6 errors are words I really said but stumbled on ("taking quiet" and "walked in the shop"). Whisper dropped these false starts and wrote the sentence I meant. Every word it did write was correct.
- **Google.** It kept the stumbles but got 5 words wrong: "an" became "and", "has" became "as", "closed the street" became "close to Street", and "walked" became "walk".

## 2. Cost analysis

Prices were checked on the official pages on 4 December 2026: [OpenAI pricing](https://platform.openai.com/docs/pricing) and [Google Speech-to-Text pricing](https://cloud.google.com/speech-to-text/pricing).

| Monthly volume | Whisper ($0.006/min) | Google standard ($0.016/min) | Google batch ($0.003/min) |
|---|---|---|---|
| This 41 s clip | $0.0041 | $0.0110 | $0.0021 |
| 100 hours | $36 | $96 | $18 |
| 500 hours | $180 | $480 | $90 |
| 1,000 hours | $360 | $960 | $180 |

Ways to save:
- OpenAI's `gpt-4o-mini-transcribe` costs $0.003 a minute.
- Google's batch mode is cheapest, but it isn't real-time.
- Removing long silences before upload shortens the billed audio.

## 3. Performance insights

- **WER alone is misleading.** Whisper had the higher WER, but its transcript is the more useful one: it has punctuation and capitals, and it contains no wrong words. Its "errors" are cleaned-up stumbles.
- **Google is more verbatim.** It kept the stumbles but swapped short words. Changes like "has" to "as" and "closed the" to "close to" can change the meaning.
- **Whisper was faster:** 3.4 s against 6.0 s for 41 s of audio.
- **Formatting matters.** Whisper writes numbers as digits ("7 o'clock") and uses US spelling, while Google wrote "7:00" and British spelling. Without cleaning the text first, WER would count these as errors.

## 4. Recommendation

**Use Whisper for meeting transcription**, under these conditions:

1. **The goal is readable notes, not a word-for-word legal record.** Whisper drops false starts. If a verbatim record is required, look at Google or a verbatim setting.
2. **Run a second test on real meeting audio first.** That means several speakers, accents, cross-talk and laptop microphones. This test used one clear speaker reading a script, which is the easiest case.
3. **Split long recordings.** The Whisper API accepts files up to 25 MB, so hour-long meetings must be cut into chunks.
4. **Check data protection.** Meeting audio holds personal data, so confirm GDPR terms and where the data is processed before going live.

At 500 hours a month, Whisper costs about $180, compared with $480 for Google standard, and it gave the cleaner text in this test.
