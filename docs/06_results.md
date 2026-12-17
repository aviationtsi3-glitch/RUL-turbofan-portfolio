# 9. Results

[← Home](../README.md)

**Contributor(s):** ✏️ TO FILL

All numbers come from [src/RUL_FD001.ipynb](../src/RUL_FD001.ipynb) (random seed 42). The raw output is in [results/results.json](../results/results.json).

## Validation (20 held-out training engines)

| Model | RMSE (cycles) |
|---|---|
| Mean RUL (reference) | 41.6 |
| Linear Regression | 21.2 |
| Random Forest | 18.1 |

## Test (last cycle of the 100 FD001 test engines)

| Model | RMSE (cycles) | MAE (cycles) | R² |
|---|---|---|---|
| Mean RUL (reference) | 43.1 | 35.9 | −0.07 |
| Linear Regression | 22.3 | 17.7 | 0.71 |
| **Random Forest** | **20.0** | **14.6** | **0.77** |

- The Random Forest's RMSE is **54% lower** than the reference and **11% lower** than Linear Regression.
- The ranking is the same on validation and test, so the result is consistent.

![Model comparison](../results/model_comparison.png)

## Predicted vs true RUL (Random Forest)

![Predicted vs true RUL](../results/rf_pred_vs_true.png)

- Each dot is one test engine; the yellow line is a perfect prediction.
- **Close to failure (left side) the predictions are very accurate**, which is when accuracy matters most.
- Far from failure the spread is wider. Because of the 125-cycle cap, the model never predicts much above 125, so engines with a true RUL of 130–145 are under-predicted.

## Safety check

**16 of 100 test engines** were over-predicted by more than 20 cycles. In service these would be the risky cases, because the model would suggest more remaining life than the engine really has. A real system would need uncertainty ranges and conservative alert thresholds.

## Which sensors matter

![Feature importance](../results/feature_importance.png)

| Rank | Sensor | Importance |
|---|---|---|
| 1 | s4: T50, LPT outlet temperature | 0.652 |
| 2 | s9: Nc, physical core speed | 0.107 |
| 3 | s11: Ps30, HPC outlet static pressure | 0.089 |
| 4 | s14: NRc, corrected core speed | 0.024 |
| 5 | s15: BPR, bypass ratio | 0.019 |

This makes physical sense: as the high-pressure compressor degrades, the engine runs hotter and works harder to deliver the same thrust.

## Interpretation

- For a classical model on FD001, an RMSE of about 20 cycles is in the normal range. Published deep learning models (CNN, LSTM) report lower errors, so there is room to improve.
- Limitations: simulated data, one operating condition and one fault mode, no uncertainty range, and a simple model.
