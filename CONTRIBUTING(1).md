# Contributing to the Nanofluidics preview

Drafted at 2026-12-20T23:52:45Z for preview v0.1.0. Use the actual UTC time for each new contribution or run; do not reuse this date as proof of execution or publication.

1. Run `python3 preview.py --verify`. Do not edit archived summary rows in place; put extensions in a new, dated results directory.
2. Open an issue describing a concrete hypothesis and a matched control. Keep calibration measurements, simulations, and literature results distinct.
3. Before submitting, include the smallest independently readable result and its provenance. Remove secrets, account links, and any unpublished source material not cleared by its author.

## Useful first contributions

- Independently check length-matched open cases with bore, flow speed, diffusivity and binding held fixed. If testing curvature numerically, document what transverse motion is actually resolved.
- Compare flow at matched free concentration and report capture per pass, net uptake per second, and mass-balance residual together.
- Test scan timing against a nonbinding tracer and positive control. Report repeatability and false contrast separately from true signal recovery; compare laser-off and laser-on blank conditions.

## UTC record template

```text
UTC timestamp (ISO 8601):
Contributor and Git revision:
Inputs and SHA-256:
Software and version:
Scenario: geometry, U/Q, conditions and units:
Model or physical measurement; calibration status:
Hypothesis and matched control:
Normalization and pass/lap definition:
Results and uncertainty:
Limits, failures, and next verification step:
```
