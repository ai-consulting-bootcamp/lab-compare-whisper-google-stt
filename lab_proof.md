# Lab Proof - M1.08

Author: Isata Dionne Koroma
Date: 1 January 2027

## 1. Lab Goal and Artefacts

Compare OpenAI Whisper and Google Speech-to-Text
using two speakers and human-verified references.

Implemented:
- whisper_transcription.py
- google_transcription.py
- calculate_wer.py
- Automated tests in tests/

## 2. Input, Run and Evidence

Input: audio/speaker_b_final.wav

Actual API run:

    python google_transcription.py \
      --input audio/speaker_b_final.wav \
      --project ironhack-stt-evaluation \
      --output-dir outputs \
      --prefix speaker_b_google

Evidence:
- [Google transcription](outputs/speaker_b_google_transcription.txt)
- [WER results](outputs/speaker_b_google_wer.json)
- [Human reference](ground_truth/speaker_b.txt)

Measured WER: 4.49%.
Execution time: 11.667 seconds.

Test command:

    python -m pytest -q

Observed result: 11 tests passed.

The API measurements are real. Automated API
request tests use mocked responses.

## 3. Final Output

- [Evaluation report](evaluation_report.md)
- [Cost analysis](cost_analysis.md)
- [Speaker comparison](speaker_comparison.md)
- [Learning reflection](reflection.md)

Combined WER:
- Whisper: 0%
- Google STT: 9.50%

## 4. Failure and Limitations

Google Cloud authentication initially failed
because the required OAuth permission was not
granted. Reauthorisation resolved the issue.

Only two speakers were evaluated. Reference
verification bias, language setting differences
and single execution measurements limit
generalisability.

Speaker B was an independent participant,
not an Ironhack course partner.

## 5. Reusable Rule

Verify the environment and protect credentials
before installing dependencies or calling APIs.

Use identical input files for competing services,
verify input fingerprints, independently check
ground truth, apply consistent normalisation
and document measured results and limitations.
