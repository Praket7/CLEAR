# Methods

## Research question

Can a fixed model estimate whether a lake will experience a satellite-observed cyanobacterial bloom during the following week more accurately than a persistence forecast?

### Outcome

The endpoint is a lake-level indicator derived from the native seven-day maximum CyAN V6 satellite composite. The frozen protocol takes the spatial median after the specified chlorophyll-a proxy conversion, requires at least ten valid pixels and at least 50% coverage, and defines a positive event at 12 micrograms per liter or greater. The weekly maximum is formed at the pixel level; it is not the maximum of a sequence of lake medians. An unavailable composite or insufficient coverage is unknown, not a negative observation.

### Predictors

The source contract uses 380 daily satellite products (days 381 through 2 before the target origin) and four NOAA GEFS forecast cycles, each with 28 lead slots from 30 to 192 hours at six-hour spacing. Satellite summaries describe recent conditions, temporal history and spatial structure. Weather summaries, lake morphology, watershed characteristics and regional peer information provide additional context.

The complete feature design has 374 columns. The expanded implementation preserves the original cohort's peer graph. Additional lakes consult only original-cohort neighbors, using up to 16 neighbors within the specified 100 km and 300 km radii. Distance and availability constrain peer support. Current archive access alone does not prove that a source was published before a historical forecast origin.

### Prediction

The frozen reference uses G1 and G4 probabilities. Where their classifications at a threshold of 0.5 agree, the final probability is

```
p = 0.75 * p_G1 + 0.25 * p_G4
```

Otherwise the G4 probability is retained. This preserves G4's threshold decisions. The broader inference system contains ten fitted model heads and explicit fallback routes for incomplete satellite and weather histories. A structurally ineligible lake or a lake without usable recent observations receives no probability. The complete source and model runtime is not included in this public release.

The implemented combination rule is in [model.py](../src/clear_research/model.py). The source schedule and geographic nearest-reference diagnostic are in [calendar.py](../src/clear_research/calendar.py) and [geography.py](../src/clear_research/geography.py).

## Evaluation

Historical development metrics use the same issued, known-outcome records for all compared models. Brier score measures squared probability error; average precision describes precision-recall performance. Macro average precision averages the results of lakes having both classes. Pooled metrics combine observations across lakes.

Unknown outcomes and missing probabilities are retained in denominators. Onset diagnostics require a known negative in the immediately preceding week. A matched false-alert calculation compares missed onset events at the reference's false-alert burden, with randomized ties as a descriptive diagnostic rather than an operational threshold.

The research uses paired spatial-temporal weighting and sensitivity analyses to account for dependence among lakes and weeks. The public statistical module includes the tie-aware average precision, weighting and matched-false-alert operators and a common-support example. It is not a complete authorized real-outcome evaluation pipeline.

## Prospective study

The proposed scientific design retains all 775 original lakes across 52 Sunday-start target weeks. Forecasts must be independently acknowledged before target start. Outcome capture and the final 30-day lock are handled separately. A one-shot evaluation follows the final lock and independent permission. Primary acceptance includes a macro average precision improvement over persistence, minimum statistical support and positive paired uncertainty bounds; secondary criteria include Brier improvement and the 15% matched onset improvement requirement. The study has not been activated.

See [independent evaluation](evaluation.md) for the distinct proposed operating pilot.
