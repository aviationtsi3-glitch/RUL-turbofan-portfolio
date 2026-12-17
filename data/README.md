# Data

[← Home](../README.md) · Full description: [Data set page](../docs/04_data.md)

| File | Description |
|---|---|
| `train_FD001.txt` | 100 training engines, run to failure (20,631 rows × 26 columns, space-separated) |
| `test_FD001.txt` | 100 test engines, stopped before failure (13,096 rows) |
| `RUL_FD001.txt` | True remaining useful life for the last cycle of each test engine |
| `NASA_readme.txt` | NASA's original description of the dataset |

Source: NASA Ames Prognostics Center of Excellence, C-MAPSS (Saxena et al., 2008), copy from https://doi.org/10.5281/zenodo.15346912. Pre-processing (RUL label, removed channels, normalisation, smoothing) is done in the notebook and described on the [Methodology page](../docs/05_methodology.md).
