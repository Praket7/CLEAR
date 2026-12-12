# Results and limitations

## Historical development evaluation

The original schedule contained 120,900 lake-weeks. There were 1,550 chronological exclusions, 109,732 known outcomes and 9,618 remaining in-scope unknown outcomes. Of the known outcomes, 106,941 had common available predictions and 2,791 were unissued. The recorded historical probabilities are conditioned on known outcomes.

R35's common-support Brier score is 0.0284687002, per-lake macro average precision 0.67897737, pooled average precision 0.92232599 and AUROC 0.98482071. See [development.json](../results/development.json) for the full set of reference model metrics. G1 achieves lower Brier error than R35; R35 is not superior on every metric. A later controlled spatial-patch experiment passed only three of nine improvement criteria and was not adopted.

The original matched false-alert onset criterion remains unmet. At threshold 0.5, 95 of 675 isolated events were detected. The results are development estimates, not independent prospective validation.

## Geographic transfer

| Population | Lakes |
| --- | ---: |
| Original cohort | 775 |
| Additional eligible lakes | 1,356 |
| Additional structural abstentions | 54 |
| Retained registry | 2,185 |

Of the eligible additions, 961 are at least 100 km from the nearest original-cohort lake, and 464 have no reference peer within 300 km. The median nearest-reference distance is approximately 222 km. A comparison of seven static predictors found 139 eligible additions with at least one observed predictor outside the original 1st–99th percentile range. Complete-case environmental similarity is not evidence of predictive skill.

A single December 6 retrospective source reconstruction exercised all 374 feature columns using 341 of 380 exact daily inputs and three of four weather cycles. The original inference commitments reproduced exactly. This does not establish historic pre-origin availability or performance across seasons.

See [geographic_transfer.json](../results/geographic_transfer.json) for the aggregate distribution-shift and calibration results.

## External comparisons

The published EPA historical output aligns forecasts and observations in the same row. The full archive's time convention, mask and outcome definition require independent verification before a fair comparison can be made. Comparing scores from different time periods or populations does not establish superiority.

The proposed Seneca Lake biological study would compare historical probabilities with independent microscopy-derived cyanobacterial biovolume. Cell density, organism density, flow cytometry and laboratory chlorophyll-a are separate measurements. No biological matchups have been independently confirmed.

The full prospective study, actual expanded-lake accuracy and independent technical review remain outstanding. No operational or public-health claims are made.
