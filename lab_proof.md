# Lab Proof — Compare Whisper vs Google STT

## 1. Lab Objective

The objective of this lab was to test speech-to-text transcription, evaluate transcription accuracy using Word Error Rate (WER), and analyse the cost of using the Whisper API.

## 2. Code and Workflow

The workflow was implemented using Python.

Supporting scripts:

- `generate_synthetic_audio.py` — generates the audio input.
- `whisper_transcription.py` — sends the audio to the Whisper API.
- `evaluate_whisper.py` — calculates WER using jiwer.

## 3. Input

The audio input was:

- `synthetic_speech.wav` — synthetic English speech generated using macOS `say`.
- `ground_truth.txt` — reference transcript verified against the audio.
- `synthetic_speech_text.txt` — original text used to generate the audio.

## 4. Execution

Whisper transcription was executed with:

```bash
python whisper_transcription.py
```

The API key was loaded from the existing environment configuration.

The WER evaluation was executed with:

```bash
python evaluate_whisper.py
```

## 5. Evidence and Results

Whisper successfully generated a transcription saved in:

- `whisper_transcription.txt`

The WER evaluation produced:

| Metric | Result |
|---|---:|
| Word Error Rate | 5.41% |
| Accuracy (1 − WER) | 94.59% |
| Correct words | 70 |
| Substitutions | 3 |
| Insertions | 0 |
| Deletions | 1 |

The results were saved in `wer_results.json`.

## 6. Final Output

The evaluation report is available in:

- `whisper_evaluation_report.md`

The estimated Whisper API cost for the 32.88-second recording was approximately $0.00329.

## 7. Failure or Limitation

The original exercise requested a personal voice recording. Instead, synthetic speech was generated using macOS `say`.

No partner was assigned, so the partner comparison could not be completed.

The results currently cover Whisper only. A Google Speech-to-Text comparison has not been included.

## 8. Supporting Files

All supporting files are located in this folder:

- `generate_synthetic_audio.py`
- `synthetic_speech.wav`
- `synthetic_speech_text.txt`
- `ground_truth.txt`
- `whisper_transcription.py`
- `whisper_transcription.txt`
- `evaluate_whisper.py`
- `wer_results.json`
- `whisper_evaluation_report.md`