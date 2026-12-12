# CLEAR

**Weekly cyanobacterial bloom forecasting for inland lakes**

CLEAR is a student research project investigating whether satellite observations, forecast weather and lake characteristics can predict cyanobacterial blooms one week ahead. The aim is to support research into monitoring prioritization, not to replace existing water-quality programs.

## Research results

The reference model, R35, was evaluated on retrospective development data from 775 lakes in the contiguous United States. The comparison below uses the same 106,941 lake-weeks with known outcomes and available predictions in 2018–2020.

| Model | Brier score ↓ | Macro average precision ↑ | AUROC ↑ |
| --- | ---: | ---: | ---: |
| Persistence | 0.037822 | 0.605819 | 0.922034 |
| Earlier CLEAR model (V1) | 0.035050 | 0.662943 | 0.967638 |
| G1 | 0.028220 | 0.674368 | 0.984836 |
| G4 | 0.029071 | 0.676643 | 0.984298 |
| **R35** | **0.028469** | **0.678977** | **0.984821** |

R35 was retained for its balance of probability error and bloom detection, rather than for the lowest Brier score alone. Its matched false-alert onset improvement over persistence was 14.12%, below the prespecified 15% criterion. The model detected 95 of 675 isolated events at a probability threshold of 0.5.

The forecasting pipeline has since been extended to a registry of 2,185 lakes, of which 2,131 meet the structural satellite-pixel requirement. The additional lakes have not yet been independently validated.

## Try the research methods

This public release contains selected implementations of the frozen probability combination, statistical metrics, source schedule, geographic diagnostics and offline archive verification. The trained model heads and reference assets are not distributed in this repository. The example uses invented probabilities and outcomes; it is not a live forecast or a reproduction of the historical benchmark.

Python 3.12:

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
PYTHONPATH=src python -m clear_research.demo
PYTHONPATH=src python -m unittest discover -s tests -v
```

On Windows, activate the environment using the appropriate shell command and set `PYTHONPATH` to `src` before running the last two commands.

## Research documentation

- [Methods](docs/methods.md): endpoint, feature design, prediction rule and evaluation.
- [Results and limitations](docs/results.md): development benchmarks and geographic transfer.
- [Independent evaluation](docs/evaluation.md): proposed offline test and research pilot.
- [Data and provenance](docs/data.md): data sources, restrictions and research record.
- [Contributions and research assistance](docs/contributions.md): authorship and disclosure.

Machine-readable aggregate results are in [results/](results/). The public release is a curated extract of the versioned private research archive; it does not include protected outcomes, correspondence, fitted weights, historical operational workspaces or internal working notes.

CLEAR is independent research. It is not an EPA product, a public-health advisory service or a predictor of toxin concentrations. No agency has adopted it, and authentic head-to-head EPA comparison remains outstanding.

**Praket Gauri** · [Citation](CITATION.cff) · [MIT source-code license](LICENSE)
