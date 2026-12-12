# Data and provenance

| Source | Research role |
| --- | --- |
| [NASA/EPA CyAN](https://www.epa.gov/water-research/cyanobacteria-assessment-network-cyan) | Native satellite bloom indicator and lagged observations |
| [EPA LakeCat](https://www.epa.gov/national-aquatic-resource-surveys/lakecat-dataset) and lake reference geometry | Lake and watershed predictors, structural mask |
| [NOAA GEFS](https://www.ncei.noaa.gov/products/weather-climate-models/global-ensemble-forecast) | Forecast weather inputs |
| [PRISM](https://prism.oregonstate.edu/) | Earlier historical development experiments |
| [EPA 2021–2023 forecast archive](https://doi.org/10.23719/1532223) | Proposed comparator; actual scoring not performed |
| [USGS microscopy](https://doi.org/10.5066/P9TP9T1D), [flow cytometry](https://doi.org/10.5066/P9D0QAB1), [laboratory measurements](https://doi.org/10.5066/P9046YOS) | Proposed local biological association |

Source revisions, retrieval times and original publication times are distinct. Historical source versions must be authenticated, not replaced silently with current archive objects.

This public repository distributes selected research code and aggregate results only. It contains no raw observations, protected labels, lake-level predictions, exact mask geometry, fitted model weights, third-party code archive, private correspondence or native dependency binaries. The MIT license applies to the released source code; it is not a redistribution license for all underlying inputs or fitted models.

The [provenance record](../results/provenance.json) binds the selected methods and aggregate excerpts to the versioned private archive. That archive retains the original experimental evidence and research-assistance records. Access to restricted assets must be arranged separately. Public aggregate results can be inspected but cannot be recomputed from row-level historical inputs using this repository alone.
