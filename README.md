# AI-Based Predictive Maintenance and Remaining Useful Life Prediction of Aircraft Turbofan Engines

**Project portfolio** · Emerging Technologies in Aviation Engineering (B-498-01) · Transport and Telecommunication Institute (TSI), Riga · 2026

| | |
|---|---|
| **Team number** | ✏️ TO FILL |
| **Team members** | Allamparambath Nandakishor (st87273) · Mohammed Shamil Kottakkal (st84902) · Adharsh Madathiparambil Ravindran (st84668) |
| **Module tutors** | Dmitry Pavlyuk, Athota Rathan Babu |
| **Final presentation** | 17 December 2026 |

## Short description

Aircraft engines are usually maintained after a failure (reactive) or at fixed intervals (preventive). Reactive maintenance is unsafe, and preventive maintenance throws away parts that still have useful life left. Our project uses **machine learning to predict the Remaining Useful Life (RUL)**: the number of flight cycles an engine can still operate before it reaches its maintenance limit. Airlines can then plan maintenance based on the engine's real condition.

We used the **NASA C-MAPSS FD001** turbofan dataset (100 training and 100 test engines, 21 sensors). After preparing the data (RUL capped at 125 cycles, constant channels removed, normalisation, smoothing), we compared three models. A **Random Forest** gave the best result on the 100 test engines:

| Model | RMSE (cycles) | MAE (cycles) | R² |
|---|---|---|---|
| Mean RUL (reference) | 43.1 | 35.9 | −0.07 |
| Linear Regression | 22.3 | 17.7 | 0.71 |
| **Random Forest** | **20.0** | **14.6** | **0.77** |

<img src="results/rf_pred_vs_true.png" width="480" alt="Random Forest predicted vs true RUL on the 100 test engines">

## Annotated table of contents

Contributor percentages show who worked on each item. Where one person did all of it, the name is given alone, and items done by everyone say "team".

### Process evidence

| # | Item | Short description | Contributor(s) |
|---|---|---|---|
| 1 | [Project overview](docs/01_project_overview.md) | Problem, objectives, scope, learning outcomes covered | ✏️ TO FILL e.g. Nandakishor (50%) Shamil (25%) Adharsh (25%) |
| 2 | [Project plan, Gantt chart and Kanban board](docs/02_project_plan.md) | Timeline, work packages, task board and delegation | ✏️ TO FILL |
| 3 | [Meeting minutes](docs/03_meeting_minutes.md) | Dated record of team meetings, decisions and actions | ✏️ TO FILL |
| 4 | [Presentations and feedback](docs/07_presentations_and_feedback.md) | Intermediate presentation (05.11.2026), final presentation (17.12.2026) and tutor feedback | ✏️ TO FILL |
| 5 | [Challenges and reflection](docs/08_challenges_and_reflection.md) | Technical challenges and how we solved them; each member's individual reflection | team (individual sections by each member) |

### Project artefacts

| # | Item | Short description | Contributor(s) |
|---|---|---|---|
| 6 | [Data set](docs/04_data.md) | NASA C-MAPSS FD001 source, structure, sensors used and removed ([data/](data/)) | ✏️ TO FILL |
| 7 | [Methodology](docs/05_methodology.md) | Data preparation, models, validation strategy, tools | ✏️ TO FILL |
| 8 | [Source code](src/) | Notebook [RUL_FD001.ipynb](src/RUL_FD001.ipynb) (runs in Google Colab) and [make_notebook.py](src/make_notebook.py) | ✏️ TO FILL |
| 9 | [Results](docs/06_results.md) | Metrics, plots, feature importance, safety check, interpretation ([results/](results/)) | ✏️ TO FILL |
| 10 | [Final presentation](presentation/) | Slides (TSI template), presenter notes and Q&A preparation | team |
| 11 | [AI use statement and references](docs/09_ai_use_and_references.md) | How AI tools were used; all sources cited | team |

## Repository structure

```
README.md            ← this home page
docs/                ← process evidence and documentation pages
src/                 ← source code (Jupyter notebook)
data/                ← NASA C-MAPSS FD001 data used in the project
results/             ← plots and metrics produced by the notebook
presentation/        ← final slides, presenter notes, slide build script
```

## How to reproduce the results

1. Open [src/RUL_FD001.ipynb](src/RUL_FD001.ipynb) in Google Colab (**File → Upload notebook**).
2. Click **Runtime → Run all**. The notebook downloads the NASA data automatically (about 12 MB) if it is not present.
3. It runs in about one minute and prints the results table above. The random seed is fixed (42), so the results can be repeated.
