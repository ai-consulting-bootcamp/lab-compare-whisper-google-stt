# Recording Quality Assurance Log

Author: Isata Dionne Koroma
Lab: M1.08 - Speech-to-Text Evaluation
Benchmark date: 1 January 2027
QA review date: 2 January 2027

## 1. Objective

Provide privacy-safe recording validation evidence
in response to the automated lab reviewer feedback,
without publishing private voice recordings.

## 2. Quantitative Audio Assessment

Measurements were obtained locally using FFprobe
and FFmpeg in the whisper-tools Conda environment.

| Metric | Speaker A | Speaker B |
|---|---:|---:|
| Duration (seconds) | 59.900000 | 50.089313 |
| Codec | pcm_s16le | pcm_s16le |
| Sample rate (Hz) | 16000 | 16000 |
| Channels | 1 | 1 |
| Bit depth | 16 | 16 |
| File size (bytes) | 1916878 | 1602936 |
| Analysed samples | 958400 | 801429 |
| Mean volume (dBFS) | -38.1 | -37.8 |
| Maximum volume (dBFS) | -16.6 | -15.5 |
| Peak headroom (dB) | 16.6 | 15.5 |

Neither final recording reached the digital
signal ceiling. This does not exclude distortion
introduced earlier in the recording process.

## 3. Human Listening Assessment

Both final recordings were played locally in
QuickTime Player on 2 January 2027.

The assessment was performed by the student.

| Quality criterion | Speaker A | Speaker B |
|---|---|---|
| Speech clearly understandable | Yes | Yes |
| Noticeable background noise | No | No |
| Interruptions or overlapping voices | No | No |
| Audible distortion | No | No |
| Sufficient listening volume | Yes | Yes |

No noticeable audio-quality problems were
identified during this subjective assessment.

## 4. File Integrity Verification

SHA-256 fingerprints were recalculated and
matched the original benchmark fingerprints.

Speaker A:

ef6de2d821281ced06ee529bbe65af9d6b96b5390d9a46ee17717e60658c190d

Speaker B:

9a7c3b4877bf202b8f879bf0399698e923443d9aae3ba41c9182f6dc7035b9d7

Supporting evidence:

[Benchmark metadata](outputs/benchmark_metadata.json)

## 5. Reproducible Validation Commands

Technical audio inspection:

    for speaker in a b; do
      conda run -n whisper-tools ffprobe \
        -v error \
        -show_entries stream=codec_name,sample_rate,channels,bits_per_sample:format=duration,size \
        -of json "audio/speaker_${speaker}_final.wav"
    done

Volume analysis:

    for speaker in a b; do
      conda run -n whisper-tools ffmpeg \
        -hide_banner \
        -i "audio/speaker_${speaker}_final.wav" \
        -af volumedetect -f null -
    done

File integrity:

    shasum -a 256 audio/speaker_a_final.wav audio/speaker_b_final.wav

## 6. Interpretation and Limitations

Both recordings have consistent technical formats
and similar average signal levels.

Although the measured average levels are relatively
quiet, both recordings were intelligible during
human playback.

The available evidence does not establish that
volume, accent or other speaker characteristics
caused the differences in transcription performance.

The human listening assessment is subjective and
was not performed by an independent reviewer.

This assessment verifies recording quality, not
independent ground-truth transcription accuracy.

Private recordings remain excluded from Git.
No real patient data was used.

No recordings were modified and no additional
paid API requests were made during this QA review.
