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

## Second-Round Review: Pricing and Calculation Precision

Review date: 2 January 2027.

### Historical Pricing Tiers

| Provider | Model | Pricing basis | USD/min | Reference date |
|---|---|---|---:|---|
| OpenAI | whisper-1 | Standard API transcription rate | 0.006 | 1 January 2027 |
| Google Cloud | STT V2 long | Standard synchronous recognition, low-volume rate assumption | 0.016 | 1 January 2027 |

The rates are those recorded for the original benchmark.
They are not a new pricing quotation or verified invoice.

### Exact Audio Durations

Durations were calculated from WAV sample counts
divided by the sample rate of 16000 Hz.

Speaker A:

958400 / 16000 = 59.9 seconds.

Speaker B:

801429 / 16000 = 50.0893125 seconds.

Combined duration:

59.9 + 50.0893125 = 109.9893125 seconds.

Combined minutes:

109.9893125 / 60 = 1.833155208333... minutes.

### Duration-to-Cost Calculations

OpenAI Whisper:

Speaker A:
(59.9 / 60) x 0.006 = USD 0.00599

Speaker B:
(50.0893125 / 60) x 0.006 = USD 0.00500893125

Total:
(109.9893125 / 60) x 0.006 = USD 0.01099893125

Google Cloud Speech-to-Text V2:

Speaker A:
(59.9 / 60) x 0.016 = USD 0.015973333333...

Speaker B:
(50.0893125 / 60) x 0.016 = USD 0.01335715

Total:
(109.9893125 / 60) x 0.016 = USD 0.029330483333...

Combined provider cost:

USD 0.01099893125 + USD 0.029330483333...
= USD 0.040329414583...

### Interpretation

Speaker B's shorter recording produces a lower
estimated transcription cost with both providers.

At the historical rate assumptions, Whisper is
62.5% cheaper than standard Google STT V2.

The third-party ground truth review and WER
recalculations did not require additional API calls
and therefore did not increase API transcription costs.

### Billing Limitations

These are duration-proportional estimates.

Actual charges may differ due to provider-specific
billing increments, applicable pricing tiers,
taxes, credits, discounts and currency conversion.

Intermediate durations were not rounded before
calculating the estimated costs.

Historical pricing sources are documented in the
preceding Pricing Sources section.
