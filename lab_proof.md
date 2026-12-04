# Lab Proof: Whisper Evaluation (WER and cost)

## 1. Lab goal and artifact

**Goal:** Evaluate how accurate and how expensive the OpenAI Whisper API is, so a client can decide whether to use it at scale. I recorded my own audio, transcribed it, made a human-corrected ground truth, calculated Word Error Rate (WER), and analyzed cost.

**Artifact I changed:** `eval_whisper.ipynb` (all code). It produces the files below.

**Supporting files (next to this file):**
- `audio/my_audio.m4a` (my recording)
- `outputs/whisper_transcript.txt` (raw Whisper output)
- `outputs/ground_truth.txt` (corrected by hand)
- `outputs/wer_results.json` (metrics and error list)
- `outputs/evaluation_report.md` (1-page report with recommendation)

## 2. Input and evidence

**Input:** `audio/my_audio.m4a`, 50.1 s, me speaking, with names, numbers, and technical terms.

**Run:** `whisper-1`, `language="en"`, `temperature=0`, no prompt. It took 3.0 s.

**Whisper output:**
> Hello, my name is Seema, and I live in Berlin. Today is the 4th of December, and I am testing a speech recognition system. I'm studying Python, machine learning, and the OpenAI API. Yesterday I installed FFmpeg and a library called PyDub, and I ran a model called Whisper on a 3-minute recording. My friend Sri thinks that Kubernetes and PostgreSQL are the hardest tools to learn, but I think Scikit-learn is harder. The workshop costs a lot, and it started on November 30th. After that, I wanted to visit Cukenhof and Vienna. Thank you for listening.

**Ground truth (corrected while listening):**
> Hello, my name is Seema, and I live in Berlin. Today is the fourth of December, and I'm testing a speech recognition system. I'm studying Python, machine learning, and the OpenAI API. Yesterday I installed ffmpeg and a library called pydub, and I ran a model called Whisper on a three-minute recording. My friend Shree thinks that Kubernetes and PostgreSQL are the hardest tools to learn, but I think scikit-learn is harder. The workshop costs a lot, and it started on November 30th. After that, I want to visit Keukenhof and Vienna. Thank you for listening.

**WER calculation** (`jiwer.process_words`; text lowercased, punctuation removed):
```
WER: 0.0714 (7.14%)
Accuracy: 92.86%
Substitutions: 6 | Insertions: 1 | Deletions: 0 | Correct: 92
Reference words: 98 | Whisper words: 99

Error examples:
{'type': 'substitute', 'reference': 'fourth', 'whisper': '4th'}
{'type': 'insert', 'reference': '', 'whisper': 'i'}
{'type': 'substitute', 'reference': "i'm", 'whisper': 'am'}
{'type': 'substitute', 'reference': 'three', 'whisper': '3'}
{'type': 'substitute', 'reference': 'shree', 'whisper': 'sri'}
{'type': 'substitute', 'reference': 'want', 'whisper': 'wanted'}
{'type': 'substitute', 'reference': 'keukenhof', 'whisper': 'cukenhof'}
```

**Check by hand:** (6 + 1 + 0) errors / 98 reference words = 0.0714, which matches the output.

**Cost analysis** (whisper-1 at $0.006 per minute):
```
Scenario                Minutes   Cost (USD)   Per year (x12)
this audio file             0.8         0.01                -
1 hour                     60.0         0.36                -
10 hours                  600.0         3.60                -
100 hours / month        6000.0        36.00           432.00
300 hours / month       18000.0       108.00         1,296.00
```

## 3. Final output

The final output is `outputs/evaluation_report.md`. Summary:
- **Accuracy:** WER 7.14% (92.86% accuracy). 4 of the 7 errors are formatting differences (`fourth`/`4th`, `three`/`3`, `I'm`/`I am`). Ignoring those, the WER would be about 3.06%.
- **Real mistakes:** two name spellings (Shree -> Sri, Keukenhof -> Cukenhof) and one tense error (want -> wanted).
- **Speed:** 17 times faster than real time (3.0 s for 50.1 s).
- **Cost:** about $0.36 per hour, or about $108 per month at 300 hours.
- **Recommendation:** use Whisper for first drafts of clear audio, add human review for names, and test on real multi-speaker meeting audio before scaling.

[Pair comparison: write one line here with your partner's WER and the main difference, or "not completed".]

## 4. Failure or limitation

- **Failure:** The Whisper step crashed with `FileNotFoundError: No such file or directory: 'outputs/whisper_transcript.txt'`. The API call had worked, but the `outputs/` folder did not exist in the folder my notebook runs from. **Fix:** I added `Path("outputs").mkdir(exist_ok=True)` before writing files. The transcript was still in memory, so I did not call the API again.
- **Limitation 1:** WER treats "4th" vs "fourth" and "I'm" vs "I am" as errors, even though the meaning is identical. This inflated the WER from about 3% to 7%.
- **Limitation 2:** The ground truth started from Whisper's own output, so errors I did not notice would count in Whisper's favour.
- **Limitation 3:** One speaker, 50 seconds, quiet room. This does not show how Whisper handles meetings with several speakers or noise.
- **Unanswered question:** Would giving Whisper a name list in the `prompt` parameter fix "Sri" and "Cukenhof"? I did not test it.

## 5. Reusable rule for my next lab

Before I trust a metric like WER, I read the individual errors and check what each one is. A single number can hide whether the errors are real mistakes or just formatting. Also: create output folders in code before writing files.