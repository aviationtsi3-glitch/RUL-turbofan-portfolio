# 1. Project overview

[← Home](../README.md)

**Contributor(s):** ✏️ TO FILL

## Problem

Engines are among the most expensive and safety-critical systems on an aircraft. Two maintenance strategies are common today:

| Strategy | How it works | Weakness |
|---|---|---|
| Reactive | Repair after a failure | Unsafe; unplanned downtime (aircraft on ground) |
| Preventive | Replace parts at fixed intervals | Removes parts that still have useful life left |
| **Predictive** | Act on the engine's measured condition | Needs a reliable estimate of remaining life |

**Key question:** *How many flight cycles does this engine have left before it reaches its maintenance limit?* That number is the **Remaining Useful Life (RUL)**. One flight cycle is one take-off and landing.

## Why AI

- Each engine records 21 sensors and 3 operating settings every cycle.
- Wear is non-linear and speeds up near the end of life.
- Signals are noisy, and every engine starts with different wear.

A physics model of all of this is very hard to build. Machine learning can learn the degradation pattern from historical run-to-failure data and apply it to a new engine.

## Objectives

1. Prepare and explore NASA turbofan sensor data.
2. Train machine learning models that predict RUL.
3. Compare the models using RMSE, MAE and R².
4. Link the RUL prediction to a maintenance decision.

## Scope

| In scope | Out of scope |
|---|---|
| NASA C-MAPSS FD001 subset (1 operating condition, 1 fault mode) | Real airline fleet data |
| Classical ML models in Python (scikit-learn) | Certification and live deployment |
| Offline evaluation on 100 test engines | Deep learning (future work) |

## Module learning outcomes covered

| Outcome | How the project addresses it |
|---|---|
| **MO1**: AI concepts, terminology, evolution and aviation applications | Overview of AI vs machine learning vs supervised regression; role of AI in predictive maintenance |
| **MO2**: critically evaluate AI tools and apply them in hands-on experiments | Comparison of a reference model, Linear Regression and Random Forest in Google Colab |
| **MO3**: apply predictive modelling to real-world aviation challenges | RUL prediction for turbofan engines, linked to maintenance planning and a safety check |
