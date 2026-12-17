# 6. Data set: NASA C-MAPSS FD001

[← Home](../README.md)

**Contributor(s):** ✏️ TO FILL

## Source

- **Dataset:** NASA Turbofan Engine Degradation Simulation (C-MAPSS), produced by the NASA Ames Prognostics Center of Excellence.
- **Reference:** Saxena, A., Goebel, K., Simon, D., & Eklund, N. (2008). *Damage propagation modeling for aircraft engine run-to-failure simulation.* PHM 2008. https://doi.org/10.1109/PHM.2008.4711414
- **Download used:** NASA's copy on Zenodo, https://doi.org/10.5281/zenodo.15346912 (file `CMAPSSData.zip`, 12.4 MB). The download link on data.nasa.gov did not work during the project; see [Challenges](08_challenges_and_reflection.md).
- **Files in this repository** ([data/](../data/)): `train_FD001.txt`, `test_FD001.txt`, `RUL_FD001.txt`, and NASA's original `NASA_readme.txt`.

## What the data is

C-MAPSS simulates a large commercial turbofan engine. Each engine starts with different, unknown initial wear and develops a fault during the series. Sensor noise is added to make the data realistic.

| Subset FD001 | Value |
|---|---|
| Training engines | 100 (run until failure) |
| Test engines | 100 (stop some time before failure; true RUL given in `RUL_FD001.txt`) |
| Training rows | 20,631 |
| Test rows | 13,096 |
| Training engine life | 128 to 362 cycles |
| Operating conditions | 1 (sea level) |
| Fault mode | 1 (high-pressure compressor, HPC, degradation) |

Each row is one cycle of one engine, with 26 columns: engine number, cycle number, 3 operating settings and 21 sensors.

## Sensors

Sensor names follow Saxena et al. (2008).

**Kept (14 sensors):**

| Column | Symbol | Meaning |
|---|---|---|
| s2 | T24 | Total temperature at LPC outlet |
| s3 | T30 | Total temperature at HPC outlet |
| s4 | T50 | Total temperature at LPT outlet |
| s7 | P30 | Total pressure at HPC outlet |
| s8 | Nf | Physical fan speed |
| s9 | Nc | Physical core speed |
| s11 | Ps30 | Static pressure at HPC outlet |
| s12 | phi | Ratio of fuel flow to Ps30 |
| s13 | NRf | Corrected fan speed |
| s14 | NRc | Corrected core speed |
| s15 | BPR | Bypass ratio |
| s17 | htBleed | Bleed enthalpy |
| s20 | W31 | HPT coolant bleed |
| s21 | W32 | LPT coolant bleed |

**Removed (10 channels, standard deviation below 0.01 in FD001, so no information about wear):** operating settings 1–3, and sensors s1 (T2), s5 (P2), s6 (P15), s10 (epr), s16 (farB), s18 (Nf_dmd), s19 (PCNfR_dmd).

## Exploration

Smoothed, normalised sensors for training engine 1. As the engine approaches failure, temperatures (s2, s4) and HPC static pressure (s11) rise, while s12 falls:

![Sensor trends for engine 1](../results/sensor_trends_engine1.png)
