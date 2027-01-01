# Learning Reflection - Lab M1.08

## 1. Evaluation Metrics
Why is WER useful for measuring transcription accuracy?

Word Error Rate provides a standardised numerical
measure of transcription errors by calculating
substitutions, insertions and deletions relative
to the number of reference words.

In this lab, Whisper achieved a combined WER of
0%, whereas Google STT achieved 9.50%.

WER enables objective comparison, although it
does not measure the clinical severity of errors.

## 2. Ground Truth
Why is human-verified ground truth important for evaluation?

Ground truth provides a reliable reference against
which AI-generated transcriptions can be evaluated.

Speaker A said "technology" instead of "terminology".
Speaker B said "in hospital" instead of "in a hospital".

The reference must reflect actual spoken words,
rather than the intended script.

Human verification reduces evaluation errors.
However, reviewing AI outputs while verifying a
reference can introduce bias.

## 3. Cost Analysis
How do pricing models affect service deployment decisions?

API costs increase with audio processing volume.

At the standard rates evaluated, Whisper costs
$0.006 per minute and Google STT costs $0.016.

For 100 hours of audio, estimated costs are
$36 and $96 respectively.

Deployment decisions must also consider quality,
human verification, infrastructure, maintenance,
privacy and long-term model availability.

## 4. Performance Patterns
What factors affect transcription accuracy?

Potential factors include accent, pronunciation,
speaking speed, audio quality, background noise,
language configuration, model architecture and
specialised vocabulary.

Google's WER decreased from 14.44% for Speaker A
to 4.49% for Speaker B.

Whisper achieved zero normalised word errors
for both recordings.

These results demonstrate observed performance
variability, but do not establish its specific causes.

## 5. Decision Making
How do you make data-driven decisions about AI service deployment?

Data-driven decisions require defined requirements,
consistent input data, measurable evaluation criteria,
reproducible experiments and transparent documentation.

Whisper performed better in this benchmark in
accuracy, execution time and estimated API cost.

However, Speaker B expressed a preference for Google.
User preferences should be considered alongside
objective evidence.

The small sample size and the deprecation status of
whisper-1 prevent a definitive production recommendation.

## 6. Real-world Application
How would you apply this evaluation process to other AI services?

As a future Healthcare AI Consultant, I would apply
the same evaluation principles to clinical documentation,
medical image recognition, patient feedback analysis
and other AI-assisted healthcare workflows.

I would establish requirements, select representative
test data, define appropriate evaluation metrics,
compare competing solutions and assess operational
costs, clinical risks and interoperability.

Patient safety, data protection, human verification
and continuous quality monitoring must remain
central to healthcare AI implementation.

## Personal Learning Outcome

This lab strengthened my understanding of API
integration, cloud services, authentication,
audio preprocessing, dependency management,
automated testing and AI vendor benchmarking.

It demonstrated how quantitative performance
measurements and qualitative participant feedback
can support evidence-based healthcare AI consulting.
