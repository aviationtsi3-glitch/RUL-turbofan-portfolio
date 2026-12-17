# 7. Methodology

[← Home](../README.md)

**Contributor(s):** ✏️ TO FILL

## Workflow

```mermaid
flowchart LR
    A[Load data] --> B[Clean and label RUL] --> C[Build features] --> D[Train models] --> E[Evaluate on test engines] --> F[Maintenance decision]
```

**Tools:** Python, Google Colab, pandas, NumPy, scikit-learn, Matplotlib. Code: [src/RUL_FD001.ipynb](../src/RUL_FD001.ipynb).

## 1. RUL label

For each training engine: **RUL = last cycle − current cycle**.

Early in life the engine is healthy and the sensors show no wear, so the model cannot tell 300 remaining cycles from 150. We therefore **cap the label at 125 cycles**, a value commonly used in C-MAPSS studies. This is called a piecewise-linear RUL target.

## 2. Data preparation

| Step | What we did | Why |
|---|---|---|
| Remove flat channels | Dropped 10 channels with standard deviation below 0.01 | They carry no information about wear |
| Normalise | Min-max scaling to 0–1, **fitted on training data only** | Same scale for all inputs; no information from the test set |
| Smooth | 5-cycle rolling mean per engine (current and past cycles only) | Reduces sensor noise; could also work in real time |

## 3. Models

| Model | Role | Settings |
|---|---|---|
| Mean RUL | Reference: always predicts the average training RUL | none |
| Linear Regression | Simple, explainable model | default |
| Random Forest | Main model: captures non-linear wear and shows sensor importance | 200 trees, minimum 5 samples per leaf, random seed 42 |

## 4. Validation and testing

- **Validation:** the 100 training engines were split **by engine** (80 train, 20 validation), never by row. Rows of the same engine are very similar, so a row split would leak information and make results look better than they are.
- **Final test:** models were trained on all 100 training engines and evaluated on the **last available cycle of each of the 100 test engines**, compared with NASA's true RUL.
- **Metrics:** RMSE and MAE (error in cycles; lower is better), R² (share of variation explained; closer to 1 is better).
- **Safety check:** number of test engines where the RUL was **over-predicted by more than 20 cycles**. Over-prediction is the dangerous error because maintenance would come too late. The 20-cycle limit is our illustrative choice, not an approved aviation limit.

## 5. From prediction to decision

If the predicted RUL drops below a threshold, the engine is flagged so planners can schedule a shop visit in advance. The model is **decision support only**: the approved maintenance programme still applies.
