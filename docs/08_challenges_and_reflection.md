# 5. Challenges and reflection

[← Home](../README.md)

**Contributor(s):** team (each member writes their own reflection section)

## Technical challenges and how we solved them

| Challenge | What happened | How we solved it |
|---|---|---|
| Data access | The NASA download link (data.nasa.gov) and an older Amazon S3 link did not work | Used NASA's official copy of the dataset on Zenodo (doi:10.5281/zenodo.15346912); the notebook downloads it automatically |
| Uninformative sensors | 10 channels are practically constant in FD001 | Removed channels with standard deviation below 0.01 (14 sensors kept) |
| Unrealistic label early in life | A healthy engine looks the same at 300 or 150 cycles left | Capped the RUL label at 125 cycles (piecewise-linear target) |
| Data leakage | Rows of the same engine are very similar; a random row split would overestimate accuracy | Split by engine (80/20) and fitted normalisation on training data only |
| Sensor noise | Raw signals are noisy | 5-cycle rolling mean using only current and past cycles |
| Safety interpretation | Average error alone hides dangerous late predictions | Added a safety check: count of engines over-predicted by more than 20 cycles (16 of 100) |

## Recommendations

- Validate on the harder subsets FD002–FD004 (six operating conditions, two fault modes).
- Try sequence models (LSTM) that use the time history of each engine.
- Add prediction intervals so planners see the uncertainty.
- Use the model only as decision support; approved maintenance programmes still apply.

## Individual reflections

> ✏️ **Each member writes their own section in their own words**, about 150–250 words. The specification asks each member to summarise **their contribution** and **how they developed their skills and knowledge**. This section is graded individually, so do not copy it from each other or from a tool.

### Allamparambath Nandakishor (st87273)
- **My contribution:** ✏️
- **What I learned / skills developed:** ✏️
- **What I would do differently:** ✏️

### Mohammed Shamil Kottakkal (st84902)
- **My contribution:** ✏️
- **What I learned / skills developed:** ✏️
- **What I would do differently:** ✏️

### Adharsh Madathiparambil Ravindran (st84668)
- **My contribution:** ✏️
- **What I learned / skills developed:** ✏️
- **What I would do differently:** ✏️
