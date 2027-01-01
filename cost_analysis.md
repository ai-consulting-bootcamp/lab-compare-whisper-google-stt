# Speech-to-Text Cost Analysis

Date: 1 January 2027

## Standard API Pricing

| Provider | Model | Cost per audio minute |
|---|---|---:|
| OpenAI | whisper-1 | $0.006 |
| Google Cloud | STT V2 long | $0.016 |

## Estimated Monthly Costs

| Audio volume | Whisper | Google STT |
|---|---:|---:|
| 1 hour | $0.36 | $0.96 |
| 10 hours | $3.60 | $9.60 |
| 100 hours | $36.00 | $96.00 |
| 1000 hours | $360.00 | $960.00 |

Formula: Cost = audio minutes x price per minute.

At these standard rates, Whisper is 62.5% cheaper.

## Experiment Costs

Speaker A: 59.90 seconds
Speaker B: 50.09 seconds

Estimated total cost:
- Whisper: $0.011
- Google STT: $0.029
- Combined: approximately $0.04

These are estimates, not actual billing records.
Credits, billing increments, taxes, discounts and
additional infrastructure costs are excluded.

## Cost Optimisation

- Remove unnecessary silence without losing speech.
- Avoid duplicate API requests.
- Monitor API usage and configure budget alerts.
- Consider batch processing for non-urgent tasks.
- Select models based on measured task performance.
- Include human verification and integration costs.

## Healthcare Implementation

The cheapest AI service is not necessarily the most
suitable clinical solution. Patient safety, clinical
terminology accuracy, privacy, interoperability,
reliability and human verification must also be assessed.

Whisper performed better in this limited benchmark.
However, whisper-1 is listed as deprecated in the
official model documentation. Supported alternatives
should be evaluated before production deployment.

## Pricing Sources

OpenAI:
https://developers.openai.com/api/docs/models/whisper-1

Google Cloud:
https://cloud.google.com/speech-to-text/pricing

Accessed: 1 January 2027
