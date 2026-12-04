# Lab proof: Compare Whisper vs Google STT (Lab M1.08)

## 1. Goal and artifacts
**Goal:** Transcribe one recording with Whisper and Google, score both against a human-verified ground truth using WER, compare cost and speed, and recommend one for a client who transcribes hundreds of hours of meetings a month.

| File | What it is |
|---|---|
| [`stt_compare.ipynb`](./stt_compare.ipynb) | All the code and outputs (Whisper, Google, WER, cost) |
| [`my_audio.m4a`](./my_audio.m4a) / [`my_audio.wav`](./my_audio.wav) | My 41 s Voice Memo, and the 16 kHz mono WAV copy both services received |
| [`transcripts/whisper.txt`](./transcripts/whisper.txt) | Whisper output |
| [`transcripts/google.txt`](./transcripts/google.txt) | Google output |
| [`transcripts/ground_truth.txt`](./transcripts/ground_truth.txt) | What I really said, stumbles included |
| [`evaluation_report.md`](./evaluation_report.md) | One-page evaluation report and recommendation |

## 2. Workflow
1. Recorded a 41 s story (about a bakery) in Voice Memos and converted it to WAV with the built-in Mac tool: `afconvert -f WAVE -d LEI16@16000 -c 1 my_audio.m4a my_audio.wav`.
2. Whisper: `client.audio.transcriptions.create(model="whisper-1", file=f, language="en")`, with the key loaded from a git-ignored `.env`.
3. Google: `speech_recognition` with `r.recognize_google(audio, language="en-US")` on the same WAV.
4. Ground truth: started from the script, listened to the recording, and added the two stumbles I actually made.
5. WER: cleaned both texts the same way (lowercase, no punctuation, digits as words, US spelling), then ran `jiwer.process_words(ref, hyp)`.
6. Cost: clip minutes × the current price per minute, plus 100, 500 and 1,000 hours a month.

## 3. One run and its evidence
**Input:** `my_audio.wav`, 41.2 s.

```
Whisper: WER 5.7% | substitutions 0, deletions 6, insertions 0   (3.4 s)
Google:  WER 4.7% | substitutions 5, deletions 0, insertions 0   (6.0 s)
```

- **Whisper** dropped my stumbles "taking quiet" and "walked in the shop" (6 words), and every word it did write was right.
- **Google** kept the stumbles but wrote "and old man", "as baked", "close to Street" and "walk to the shop".

**Cost per month:**

| Volume | Whisper | Google standard | Google batch |
|---|---|---|---|
| 100 h | $36 | $96 | $18 |
| 500 h | $180 | $480 | $90 |
| 1,000 h | $360 | $960 | $180 |

## 4. Final output
[`evaluation_report.md`](./evaluation_report.md) recommends **Whisper** for meeting notes. It's cheaper ($0.006 against $0.016 a minute), faster, and gives clean punctuated text with no wrong words. Before rollout, test it on real multi-speaker meeting audio and confirm the GDPR terms.

## 5. Failures and limitations
- **The lower WER doesn't mean the better transcript.** Google scored better (4.7% against 5.7%), but Whisper's errors were only cleaned-up stumbles, while Google's were wrong words. WER counts every word the same.
- **Formatting inflates WER.** Before cleaning, "7 o'clock" against "seven o'clock" and "neighbourhood" against "neighborhood" counted as errors. I had to normalise both texts first.
- **Google substitute.** I used the free Google web speech API through `SpeechRecognition`, not the paid Google Cloud Speech-to-Text API (no Cloud account or billing needed). The accuracy of the paid models may differ.
- **Small, easy sample.** One speaker reading a script in a quiet room, which is not like a real meeting.
- **Pair work.** No partner was available today, so Step 7 compares the two engines on my audio. The table below is ready for a partner's results.
- **Setup issue.** `ModuleNotFoundError: speech_recognition`, because the packages went into a different environment than the notebook kernel. I fixed it with `%pip install jiwer SpeechRecognition` inside the notebook.

| Pair comparison | My audio | Partner audio |
|---|---|---|
| Whisper WER | 5.7% | _to add_ |
| Google WER | 4.7% | _to add_ |
| Main error type | Whisper drops stumbles, Google swaps short words | _to add_ |

## 6. Reusable rule
**Clean both texts the same way before calculating WER, then read the errors themselves.** The number alone can rank the wrong system first.

## 7. Reflection
- **Why WER?** It's one standard number (substitutions, deletions and insertions divided by the number of reference words), so different systems and samples can be compared.
- **Why human ground truth?** Neither model knows what was really said. Here, only listening back showed that my stumbles were real, and that changed how the scores should be read.
- **Cost.** Per-minute pricing means volume drives the decision: at 500 hours a month, Whisper saves about $300 compared with Google standard.
- **What affects accuracy?** Stumbles and false starts, short words that sound alike ("has" and "as"), and number and spelling formats. Accents, noise and cross-talk still need testing.
- **Data-driven decision.** Measure on the client's own audio, combine the numbers with error examples, then weigh cost, speed and privacy.
- **Reuse.** The same steps (fixed input, ground truth, metric, cost, report) work for any AI service, such as OCR, translation or chatbots.
