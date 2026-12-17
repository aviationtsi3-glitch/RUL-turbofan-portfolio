"""Writes RUL_FD001.ipynb and runs the same cells here, saving results for the slides.
Run:  py -3.10 make_notebook.py
"""
import os
import nbformat

CELLS = [
("md", "# Remaining Useful Life (RUL) prediction: NASA C-MAPSS FD001\n"
       "Allamparambath Nandakishor (st87273), Mohammed Shamil Kottakkal (st84902), "
       "Adharsh Madathiparambil Ravindran (st84668). Emerging Technologies in Aviation Engineering, TSI.\n\n"
       "Pipeline: load data, RUL label (capped at 125), drop flat sensors, normalise, smooth, "
       "then compare Mean RUL (reference), Linear Regression and Random Forest on the 100 test engines."),
("code", '''import os, io, zipfile, urllib.request
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score

DATA_DIR = os.environ.get("CMAPSS_DIR", "data")
os.makedirs(DATA_DIR, exist_ok=True)
if not os.path.exists(os.path.join(DATA_DIR, "train_FD001.txt")):
    # NASA C-MAPSS copy published on Zenodo (doi:10.5281/zenodo.15346912)
    url = "https://zenodo.org/api/records/15346912/files/CMAPSSData.zip/content"
    zipfile.ZipFile(io.BytesIO(urllib.request.urlopen(url).read())).extractall(DATA_DIR)
print(sorted(os.listdir(DATA_DIR)))'''),
("code", '''cols = ["unit", "cycle", "set1", "set2", "set3"] + [f"s{i}" for i in range(1, 22)]
read = lambda f: pd.read_csv(os.path.join(DATA_DIR, f), sep=r"\\s+", header=None, names=cols)
train = read("train_FD001.txt")
test = read("test_FD001.txt")
true_rul = pd.read_csv(os.path.join(DATA_DIR, "RUL_FD001.txt"), header=None, names=["RUL"])["RUL"].values
print("train rows:", len(train), "engines:", train.unit.nunique())
print("test rows:", len(test), "engines:", test.unit.nunique())
print("train engine life (cycles): min", train.groupby("unit").cycle.max().min(),
      "max", train.groupby("unit").cycle.max().max())'''),
("md", "## 1. RUL label\nRUL = last cycle - current cycle, capped at 125 (early life looks healthy)."),
("code", '''CAP = 125
train["RUL"] = train.groupby("unit").cycle.transform("max") - train.cycle
train["RUL_cap"] = train.RUL.clip(upper=CAP)'''),
("md", "## 2. Drop flat sensors, normalise, smooth"),
("code", '''candidates = ["set1", "set2", "set3"] + [f"s{i}" for i in range(1, 22)]
flat = [c for c in candidates if train[c].std() < 0.01]
features = [c for c in candidates if c not in flat]
print("dropped (flat):", flat)
print("kept features:", features)

lo, hi = train[features].min(), train[features].max()   # fitted on training data only
def prepare(df, window=5):
    out = df.copy()
    out[features] = (out[features] - lo) / (hi - lo)
    out[features] = out.groupby("unit")[features].transform(lambda x: x.rolling(window, min_periods=1).mean())
    return out
train_p, test_p = prepare(train), prepare(test)'''),
("code", '''# Exploration: a few sensors for one engine
eng = train_p[train_p.unit == 1]
fig, ax = plt.subplots(figsize=(8, 3.5))
for c in ["s2", "s4", "s11", "s12"]:
    ax.plot(eng.cycle, eng[c], label=c)
ax.set(xlabel="cycle", ylabel="normalised value", title="Engine 1: smoothed sensors towards failure")
ax.legend(); plt.tight_layout(); plt.savefig("sensor_trends_engine1.png", dpi=200); plt.show()'''),
("md", "## 3. Validation split by engine (80 train / 20 validation engines)"),
("code", '''rng = np.random.default_rng(42)
units = train_p.unit.unique()
val_units = rng.choice(units, size=20, replace=False)
tr, va = train_p[~train_p.unit.isin(val_units)], train_p[train_p.unit.isin(val_units)]

def make_models():
    return {
        "Mean RUL (reference)": None,
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=200, min_samples_leaf=5, random_state=42, n_jobs=-1),
    }

rmse = lambda y, p: float(np.sqrt(mean_squared_error(y, p)))
print("Validation RMSE (capped RUL, all rows of 20 held-out engines):")
for name, m in make_models().items():
    if m is None:
        p = np.full(len(va), tr.RUL_cap.mean())
    else:
        p = m.fit(tr[features], tr.RUL_cap).predict(va[features])
    print(f"  {name:22s} {rmse(va.RUL_cap, p):6.2f}")'''),
("md", "## 4. Final test: train on all 100 engines, predict the last cycle of each test engine"),
("code", '''last = test_p.groupby("unit").tail(1).sort_values("unit")
results, preds = {}, {}
for name, m in make_models().items():
    if m is None:
        p = np.full(len(last), train_p.RUL_cap.mean())
    else:
        m.fit(train_p[features], train_p.RUL_cap)
        p = m.predict(last[features])
        if name == "Random Forest":
            rf = m
    preds[name] = p
    results[name] = {"RMSE": rmse(true_rul, p), "MAE": float(mean_absolute_error(true_rul, p)),
                     "R2": float(r2_score(true_rul, p))}
res = pd.DataFrame(results).T.round(2)
print(res)

err = preds["Random Forest"] - true_rul
over20 = int((err > 20).sum())
print("Random Forest: test engines over-predicted by more than 20 cycles:", over20, "of", len(err))
imp = pd.Series(rf.feature_importances_, index=features).sort_values(ascending=False)
print("Top 5 sensors (feature importance):"); print(imp.head(5).round(3))'''),
("code", '''fig, ax = plt.subplots(figsize=(5.5, 4.5))
ax.scatter(true_rul, preds["Random Forest"], s=28, color="#002F68", alpha=0.8, label="test engine")
lim = [0, max(true_rul.max(), preds["Random Forest"].max()) + 10]
ax.plot(lim, lim, "--", color="#F7C22D", lw=2, label="perfect prediction")
ax.set(xlim=lim, ylim=lim, xlabel="True RUL (cycles)", ylabel="Predicted RUL (cycles)",
       title="Random Forest: predicted vs true RUL (FD001 test)")
ax.legend(loc="upper left"); ax.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("rf_pred_vs_true.png", dpi=200)
plt.show()'''),
("md", "## 5. Model comparison and feature importance"),
("code", '''fig, ax = plt.subplots(figsize=(7, 3.8))
x = np.arange(len(res)); w = 0.38
ax.bar(x - w/2, res["RMSE"], w, label="RMSE", color="#002F68")
ax.bar(x + w/2, res["MAE"], w, label="MAE", color="#F7C22D")
for i, (r_, m_) in enumerate(zip(res["RMSE"], res["MAE"])):
    ax.text(i - w/2, r_ + 0.8, f"{r_:.1f}", ha="center", fontsize=9)
    ax.text(i + w/2, m_ + 0.8, f"{m_:.1f}", ha="center", fontsize=9)
ax.set_xticks(x); ax.set_xticklabels(res.index)
ax.set(ylabel="error (cycles)", title="Test error by model (lower is better)")
ax.legend(); ax.grid(axis="y", alpha=0.3); plt.tight_layout()
plt.savefig("model_comparison.png", dpi=200); plt.show()

fig, ax = plt.subplots(figsize=(7, 3.8))
imp.head(10)[::-1].plot.barh(ax=ax, color="#002F68")
ax.set(xlabel="importance", title="Random Forest: top 10 sensors"); ax.grid(axis="x", alpha=0.3)
plt.tight_layout(); plt.savefig("feature_importance.png", dpi=200); plt.show()'''),
]

nb = nbformat.v4.new_notebook()
nb.metadata["kernelspec"] = {"name": "python3", "display_name": "Python 3", "language": "python"}
nb.cells = [nbformat.v4.new_markdown_cell(src) if kind == "md" else nbformat.v4.new_code_cell(src)
            for kind, src in CELLS]
here = os.path.dirname(os.path.abspath(__file__))
nbformat.write(nb, os.path.join(here, "RUL_FD001.ipynb"))
print("wrote RUL_FD001.ipynb")

if __name__ == "__main__":
    import json
    import matplotlib
    matplotlib.use("Agg")
    os.chdir(here)
    ns = {}
    for kind, src in CELLS:
        if kind == "code":
            exec(src, ns)
    out = {"results": ns["results"], "over20": ns["over20"], "n_test": int(len(ns["true_rul"])),
           "dropped": ns["flat"], "features": ns["features"],
           "top5": ns["imp"].head(5).round(3).to_dict()}
    json.dump(out, open("results.json", "w"), indent=2)
    print(json.dumps(out, indent=2))
