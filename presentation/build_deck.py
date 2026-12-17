"""Builds the RUL presentation from the TSI template.
Run:  py -3.10 build_deck.py
"""
import copy
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.dml import MSO_LINE
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION

TEMPLATE = r"D:\Downloads\tsi-presentation-template.pptx"
import os as _os
OUT = _os.environ.get("DECK_OUT", r"D:\thesis\presentation\RUL_Turbofan_Presentation.pptx")

NAVY = RGBColor(0x00, 0x2F, 0x68)
YELLOW = RGBColor(0xF7, 0xC2, 0x2D)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
INK = RGBColor(0x1F, 0x29, 0x37)
MUTED = RGBColor(0x5B, 0x67, 0x7A)
TINT = RGBColor(0xEE, 0xF2, 0xF8)
YTINT = RGBColor(0xFE, 0xF4, 0xD6)
FONT = "Calibri"

prs = Presentation(TEMPLATE)
L = {l.name: l for l in prs.slide_layouts}

# ---------- remove template sample slides 2-12, keep title (1) and closing (13)
sldIdLst = prs.slides._sldIdLst
ids = list(sldIdLst)
for sid in ids[1:12]:
    prs.part.drop_rel(sid.rId)
    sldIdLst.remove(sid)
closing_id = list(sldIdLst)[1]
# rename the kept closing slide's part so newly added slides can't collide with its file name
from pptx.opc.packuri import PackURI
prs.slides[1].part.partname = PackURI("/ppt/slides/slide99.xml")


# ---------- helpers
def text_box(slide, x, y, w, h, paras, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, name=None, margin=0.05):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right", "margin_top", "margin_bottom"):
        setattr(tf, side, Inches(margin))
    fill_paras(tf, paras, size, color, bold, align)
    return tb


def fill_paras(tf, paras, size, color, bold, align, space_after=4):
    if isinstance(paras, str):
        paras = [paras]
    for i, p in enumerate(paras):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(space_after)
        runs = p if isinstance(p, list) else [(p, {})]
        for t, o in runs:
            r = para.add_run()
            r.text = t
            f = r.font
            f.name = FONT
            f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold)
            f.italic = o.get("italic", False)
            f.color.rgb = o.get("color", color)


def box(slide, x, y, w, h, fill=TINT, line=None, shape=MSO_SHAPE.ROUNDED_RECTANGLE, name=None,
        dashed=False, radius=0.08):
    s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        s.name = name
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(1.25)
        if dashed:
            s.line.dash_style = MSO_LINE.DASH
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        s.adjustments[0] = radius
    s.shadow.inherit = False
    s.text_frame.text = ""
    return s


def shape_text(s, paras, size=14, color=INK, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE,
               margin=0.12):
    tf = s.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    for side in ("margin_left", "margin_right"):
        setattr(tf, side, Inches(margin))
    for side in ("margin_top", "margin_bottom"):
        setattr(tf, side, Inches(0.06))
    fill_paras(tf, paras, size, color, bold, align)


def circle_num(slide, x, y, n, d=0.42, fill=NAVY, color=WHITE):
    c = box(slide, x, y, d, d, fill=fill, shape=MSO_SHAPE.OVAL, name=f"Step {n}")
    shape_text(c, str(n), size=14, color=color, bold=True, align=PP_ALIGN.CENTER, margin=0)
    return c


def content_slide(title, notes):
    s = prs.slides.add_slide(L["7_Custom Layout"])
    for ph in list(s.placeholders):
        idx = ph.placeholder_format.idx
        if idx == 15:
            ph.text_frame.text = ""
            fill_paras(ph.text_frame, title, 28, NAVY, True, PP_ALIGN.LEFT)
            ph.name = "Title"
        elif idx == 14:
            ph._element.getparent().remove(ph._element)
    s.notes_slide.notes_text_frame.text = notes
    return s


# =====================================================================
# 1  Title slide (template slide 1)
s1 = prs.slides[0]
for ph in s1.placeholders:
    idx = ph.placeholder_format.idx
    tf = ph.text_frame
    if idx == 11:
        tf.text = ""
        fill_paras(tf, [
            [("AI-Based Predictive Maintenance and Remaining Useful Life Prediction of Aircraft Turbofan Engines",
              {"size": 30, "bold": True, "color": YELLOW})],
            [("Allamparambath Nandakishor (st87273)", {"size": 15, "color": WHITE})],
            [("Mohammed Shamil Kottakkal (st84902)", {"size": 15, "color": WHITE})],
            [("Adharsh Madathiparambil Ravindran (st84668)", {"size": 15, "color": WHITE})],
            [("Emerging Technologies in Aviation Engineering", {"size": 13, "italic": True, "color": YELLOW})],
        ], 16, WHITE, False, PP_ALIGN.LEFT, space_after=4)
        tf.paragraphs[0].space_after = Pt(12)
        tf.paragraphs[4].space_before = Pt(8)
        for i, p in enumerate(tf.paragraphs):
            p.line_spacing = 1.0
            if i != 4:
                p.space_before = Pt(0)
    elif idx == 6:
        for p in tf.paragraphs:
            for r in p.runs:
                r.text = ""
        tf.paragraphs[0].runs[0].text = "17 December 2026"
s1.notes_slide.notes_text_frame.text = (
    "(~30 s) Good morning. We are Nandakishor, Mohammed Shamil and Adharsh. Our project is about using artificial intelligence "
    "to predict how many flights an aircraft turbofan engine has left before it needs maintenance. "
    "This is called Remaining Useful Life, or RUL.")

# =====================================================================
# 2  Problem statement
s = content_slide("Problem Statement", (
    "(~50 s) Engines are among the most expensive parts of an aircraft. Today airlines mostly use two strategies. "
    "Reactive: fix it after it fails, which is unsafe and causes AOG delays. Preventive: replace parts at fixed "
    "intervals, which is safe but throws away parts that still have life left. Predictive maintenance uses the "
    "engine's own sensor data to decide when maintenance is really needed. The key question of our project is: "
    "how many cycles does this engine have left?"))
text_box(s, 0.6, 1.3, 8.8, 0.5,
         "Engine maintenance must be safe and cost-effective, but today's strategies waste either safety or money.",
         size=15, color=INK)
cards = [
    ("Reactive", "Repair after failure", "Unsafe, unplanned downtime", TINT, INK),
    ("Preventive", "Replace at fixed intervals", "Removes parts with life left", TINT, INK),
    ("Predictive", "Act on real engine condition", "Right maintenance at the right time", NAVY, WHITE),
]
for i, (h, a, b, f, c) in enumerate(cards):
    x = 0.6 + i * 2.98
    card = box(s, x, 2.0, 2.78, 1.4, fill=f, name=f"Card {h}")
    shape_text(card, [[(h, {"size": 18, "bold": True, "color": YELLOW if f == NAVY else NAVY})],
                      [(a, {"size": 14, "color": c})],
                      [(b, {"size": 12, "italic": True, "color": c})]],
               anchor=MSO_ANCHOR.TOP, margin=0.18)
q = box(s, 0.6, 3.7, 8.78, 0.85, fill=YTINT, name="Key question")
shape_text(q, [[("Key question:  ", {"bold": True, "color": NAVY}),
                ("How many flight cycles does this engine have left before it fails?", {"color": INK})]],
           size=16, margin=0.25)

# =====================================================================
# 3  Why AI here
s = content_slide("Why AI Here?", (
    "(~50 s) Why not just use physics or simple rules? Each engine records 21 sensors and 3 operating settings "
    "every cycle. Wear is non-linear, the signals are noisy, and every engine degrades a bit differently. "
    "Writing a physics model for all of that is very hard. Machine learning can learn the degradation pattern "
    "directly from historical run-to-failure data, and then apply it to a new engine."))
facts = [
    ("21 + 3", "sensors and operating settings recorded every cycle"),
    ("Non-linear", "wear speeds up as the engine nears failure"),
    ("Noisy", "sensor signals hide the slow degradation trend"),
    ("Unique", "every engine starts with different wear and degrades differently"),
]
for i, (big, small) in enumerate(facts):
    col, row = i % 2, i // 2
    x, y = 0.6 + col * 2.75, 1.35 + row * 1.65
    c = box(s, x, y, 2.55, 1.45, fill=TINT, name=f"Fact {i+1}")
    shape_text(c, [[(big, {"size": 22, "bold": True, "color": NAVY})],
                   [(small, {"size": 13, "color": INK})]], anchor=MSO_ANCHOR.TOP, margin=0.15)
arr = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.05), Inches(2.6), Inches(0.5), Inches(0.5))
arr.fill.solid(); arr.fill.fore_color.rgb = YELLOW; arr.line.fill.background(); arr.name = "Arrow"
ans = box(s, 6.7, 1.35, 2.7, 3.1, fill=NAVY, name="AI answer")
shape_text(ans, [[("Machine learning", {"size": 20, "bold": True, "color": YELLOW})],
                 [("learns the degradation pattern from run-to-failure history and predicts RUL for a new engine",
                   {"size": 14, "color": WHITE})]], anchor=MSO_ANCHOR.MIDDLE, margin=0.2)

# =====================================================================
# 4  Objectives and scope
s = content_slide("Objectives and Scope", (
    "(~45 s) Our project has four objectives: prepare the NASA engine data, train machine learning models that "
    "predict RUL, compare them using standard error metrics, and show how the prediction can support a "
    "maintenance decision. The scope is one NASA subset, FD001, with offline models. Real airline data and "
    "certification are outside the scope of this student project."))
objs = ["Prepare and explore NASA turbofan sensor data",
        "Train ML models that predict Remaining Useful Life",
        "Compare models using RMSE, MAE and R\u00b2",
        "Link the RUL prediction to a maintenance decision"]
for i, o in enumerate(objs):
    y = 1.4 + i * 0.82
    circle_num(s, 0.6, y, i + 1)
    text_box(s, 1.15, y - 0.04, 4.2, 0.55, o, size=15, anchor=MSO_ANCHOR.MIDDLE)
inb = box(s, 5.75, 1.35, 3.65, 1.65, fill=TINT, name="In scope")
shape_text(inb, [[("In scope", {"size": 16, "bold": True, "color": NAVY})],
                 [("NASA C-MAPSS FD001 subset", {})],
                 [("Classical ML models in Python", {})],
                 [("Offline evaluation on test engines", {})]], size=13, anchor=MSO_ANCHOR.TOP, margin=0.18)
outb = box(s, 5.75, 3.15, 3.65, 1.4, fill=YTINT, name="Out of scope")
shape_text(outb, [[("Out of scope", {"size": 16, "bold": True, "color": NAVY})],
                  [("Real airline fleet data", {})],
                  [("Certification and live deployment", {})]], size=13, anchor=MSO_ANCHOR.TOP, margin=0.18)

# =====================================================================
# 5  Data source
s = content_slide("Data Source: NASA C-MAPSS", (
    "(~50 s) The data comes from NASA's C-MAPSS simulator, a widely used benchmark for engine prognostics, "
    "published by Saxena and colleagues in 2008. We use the FD001 subset. It has 100 engines run until failure "
    "for training and 100 engines that stop before failure for testing; for those, NASA gives the true RUL. "
    "Each cycle has 21 sensor readings such as temperatures, pressures and fan speeds, plus 3 operating "
    "settings. FD001 has one operating condition and one fault mode: high-pressure compressor degradation."))
stats = [("100", "training engines\n(run to failure)"), ("100", "test engines\n(true RUL given)"),
         ("21", "sensor channels\nper cycle"), ("1", "fault mode:\nHPC degradation")]
for i, (n, lab) in enumerate(stats):
    x = 0.6 + i * 2.22
    c = box(s, x, 1.35, 2.02, 1.75, fill=NAVY if i == 0 else TINT, name=f"Stat {i+1}")
    col = WHITE if i == 0 else INK
    shape_text(c, [[(n, {"size": 40, "bold": True, "color": YELLOW if i == 0 else NAVY})],
                   [(lab.split("\n")[0], {"size": 13, "color": col})],
                   [(lab.split("\n")[1], {"size": 13, "color": col})]], align=PP_ALIGN.CENTER, margin=0.08)
text_box(s, 0.6, 3.35, 8.8, 1.3, [
    [("What one row looks like:  ", {"bold": True, "color": NAVY}),
     ("engine id, cycle number, 3 operating settings, 21 sensors (temperatures, pressures, fan and core speeds, fuel flow)", {})],
    [("Source:  ", {"bold": True, "color": NAVY}),
     ("Saxena et al. (2008), NASA Prognostics Center of Excellence data repository; subset FD001 (one operating condition)", {})],
], size=14)

# =====================================================================
# 6  Methodology overview
s = content_slide("Methodology Overview", (
    "(~50 s) This is our workflow. First we load the raw data, then clean it and create the RUL label. Next we build "
    "features, such as smoothed sensor values. Then we train the models, evaluate them on the separate test engines, "
    "and finally turn the predicted RUL into a maintenance action. Everything was done in Python on Google Colab, "
    "using pandas, NumPy, scikit-learn and Matplotlib."))
steps = ["Load\ndata", "Clean &\nlabel RUL", "Build\nfeatures", "Train\nmodels", "Evaluate\non test", "Maintenance\ndecision"]
w, gap = 1.3, 0.2
for i, st in enumerate(steps):
    x = 0.6 + i * (w + gap)
    last = i == len(steps) - 1
    b = box(s, x, 1.55, w, 1.35, fill=YELLOW if last else NAVY, name=f"Flow {i+1}")
    a, bb = st.split("\n")
    shape_text(b, [[(str(i + 1), {"size": 20, "bold": True, "color": NAVY if last else YELLOW})],
                   [(a, {"size": 14, "bold": True, "color": NAVY if last else WHITE})],
                   [(bb, {"size": 14, "bold": True, "color": NAVY if last else WHITE})]],
               align=PP_ALIGN.CENTER, margin=0.04)
    if not last:
        ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + w + 0.02), Inches(2.12), Inches(0.16), Inches(0.22))
        ar.fill.solid(); ar.fill.fore_color.rgb = MUTED; ar.line.fill.background(); ar.name = f"Arrow {i+1}"
text_box(s, 0.6, 3.25, 8.8, 0.4, [[("Tools used", {"bold": True, "color": NAVY, "size": 16})]])
tools = ["Python", "Google Colab", "pandas", "NumPy", "scikit-learn", "Matplotlib"]
for i, t in enumerate(tools):
    x = 0.6 + i * 1.5
    p = box(s, x, 3.75, 1.35, 0.5, fill=TINT, name=f"Tool {t}", radius=0.5)
    shape_text(p, t, size=13, color=NAVY, bold=True, align=PP_ALIGN.CENTER, margin=0.02)

# =====================================================================
# 7  Data preparation and exploration
s = content_slide("Data Preparation and Exploration", (
    "(~60 s) Data preparation is where most of the work is. First we create the RUL label: for each training engine, "
    "RUL is the last cycle minus the current cycle. Early in life the engine is healthy and the sensors do not show "
    "wear, so we cap RUL at 125 cycles; the chart shows the raw label in grey and the capped label in navy for an "
    "example engine with 200 cycles. Second, we drop channels that stay constant in FD001, because they carry no "
    "information: the 3 operating settings and 7 sensors, so 14 sensors are kept. Third, we normalise the sensors to the same 0 to 1 range, and fourth, we smooth noisy signals with "
    "a rolling mean. In exploration we plotted sensors against cycles to check which ones trend towards failure."))
prep = [("RUL label", "RUL = last cycle \u2212 current cycle, capped at 125"),
        ("Remove flat sensors", "10 constant channels dropped, 14 sensors kept"),
        ("Normalise", "min-max scale every sensor to 0\u20131"),
        ("Smooth", "rolling mean to reduce sensor noise")]
for i, (h, d) in enumerate(prep):
    y = 1.35 + i * 0.82
    circle_num(s, 0.6, y + 0.04, i + 1)
    text_box(s, 1.15, y - 0.04, 3.7, 0.75, [[(h, {"bold": True, "color": NAVY, "size": 15})], [(d, {"size": 13})]],
             size=13)
cd = CategoryChartData()
cyc = list(range(0, 201, 10))
cd.categories = [str(c) for c in cyc]
cd.add_series("Raw RUL", [200 - c for c in cyc])
cd.add_series("Capped RUL (125)", [min(125, 200 - c) for c in cyc])
gf = s.shapes.add_chart(XL_CHART_TYPE.LINE, Inches(5.05), Inches(1.25), Inches(4.4), Inches(3.4), cd)
gf.name = "RUL label chart"
ch = gf.chart
ch.has_title = True
ch.chart_title.text_frame.text = "RUL label for an example 200-cycle engine"
tr = ch.chart_title.text_frame.paragraphs[0].runs[0].font
tr.size = Pt(12); tr.bold = True; tr.color.rgb = NAVY; tr.name = FONT
ch.has_legend = True
ch.legend.position = XL_LEGEND_POSITION.BOTTOM
ch.legend.include_in_layout = False
ch.legend.font.size = Pt(11); ch.legend.font.name = FONT; ch.legend.font.color.rgb = MUTED
for ser, colr, wdt in zip(ch.plots[0].series, [RGBColor(0xA9, 0xB4, 0xC4), NAVY], [1.75, 3]):
    ser.format.line.color.rgb = colr
    ser.format.line.width = Pt(wdt)
    ser.smooth = False
    ser.marker.style = None
    from pptx.enum.chart import XL_MARKER_STYLE
    ser.marker.style = XL_MARKER_STYLE.NONE
ca, va = ch.category_axis, ch.value_axis
ca.tick_labels.font.size = Pt(10); ca.tick_labels.font.color.rgb = MUTED; ca.tick_labels.font.name = FONT
va.tick_labels.font.size = Pt(10); va.tick_labels.font.color.rgb = MUTED; va.tick_labels.font.name = FONT
va.major_gridlines.format.line.color.rgb = RGBColor(0xE3, 0xE7, 0xEE)
va.format.line.fill.background()
ca.has_title = True; ca.axis_title.text_frame.text = "Cycle"
va.has_title = True; va.axis_title.text_frame.text = "RUL (cycles)"
for ax in (ca, va):
    f = ax.axis_title.text_frame.paragraphs[0].runs[0].font
    f.size = Pt(10); f.color.rgb = MUTED; f.name = FONT; f.bold = False
from pptx.oxml.ns import qn
cat_ax = ca._element
skip = cat_ax.find(qn("c:tickLblSkip"))
if skip is None:
    from lxml import etree
    skip = etree.SubElement(cat_ax, qn("c:tickLblSkip"))
skip.set("val", "5")
# tickLblSkip must come before noMultiLvlLbl in schema order
nml = cat_ax.find(qn("c:noMultiLvlLbl"))
if nml is not None:
    cat_ax.remove(skip)
    nml.addprevious(skip)

# =====================================================================
# 8  ML model usage
s = content_slide("ML Model Usage", (
    "(~60 s) This is how the models are used. The input is the prepared sensor features for each cycle. "
    "As a reference we use a 'model' that always predicts the average RUL; any real model must beat it. "
    "Then we train Linear Regression as a simple model and a Random Forest as the main model. Random Forest "
    "is an ensemble of many decision trees; it handles non-linear wear, is robust to noise, and tells us which "
    "sensors matter most. The output is the predicted RUL in cycles. If it drops below a threshold, for example "
    "30 cycles, the engine is flagged for maintenance. To avoid data leakage, we split training and validation "
    "data by engine, not by row, and we score every test engine at its last recorded cycle, where NASA gives the true RUL."))
flow = [("Input", "prepared sensor features per cycle", TINT, NAVY, INK),
        ("ML models", "Mean RUL (reference)\nLinear Regression\nRandom Forest (main)", NAVY, YELLOW, WHITE),
        ("Output", "predicted RUL in cycles", TINT, NAVY, INK),
        ("Decision", "RUL < threshold \u2192 plan maintenance", YELLOW, NAVY, NAVY)]
w = 1.95
for i, (h, d, f, hc, tc) in enumerate(flow):
    x = 0.6 + i * (w + 0.32)
    b = box(s, x, 1.35, w, 1.55, fill=f, name=f"Model flow {h}")
    paras = [[(h, {"size": 17, "bold": True, "color": hc})]] + [[(ln, {"size": 13, "color": tc})] for ln in d.split("\n")]
    shape_text(b, paras, align=PP_ALIGN.CENTER, margin=0.08)
    if i < len(flow) - 1:
        ar = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x + w + 0.06), Inches(2.0), Inches(0.2), Inches(0.26))
        ar.fill.solid(); ar.fill.fore_color.rgb = MUTED; ar.line.fill.background(); ar.name = f"Model arrow {i+1}"
why = [("Why Random Forest?", None),
       ("Captures non-linear wear without manual equations", 1),
       ("Robust to noisy sensors and outliers", 1),
       ("Shows which sensors matter most (feature importance)", 1)]
tb = text_box(s, 0.6, 3.15, 5.2, 1.5, [[("Why Random Forest?", {"bold": True, "color": NAVY, "size": 16})]], size=14)
for t, _ in why[1:]:
    p = tb.text_frame.add_paragraph()
    p.space_after = Pt(3)
    r = p.add_run(); r.text = "\u2022  " + t
    r.font.size = Pt(14); r.font.name = FONT; r.font.color.rgb = INK
val = box(s, 6.0, 3.2, 3.4, 1.35, fill=YTINT, name="Validation note")
shape_text(val, [[("Fair validation", {"size": 15, "bold": True, "color": NAVY})],
                 [("Validation split by engine (80 / 20), never by row. Test: last cycle of each of 100 test engines.",
                   {"size": 12, "color": INK})]], anchor=MSO_ANCHOR.TOP, margin=0.15)

# =====================================================================
# 9  Results (to be filled with own Colab outputs)
s = content_slide("Results", (
    "(~60 s) FILL IN WITH YOUR OWN COLAB RESULTS BEFORE PRESENTING. Read the table: RMSE and MAE are the average "
    "error in cycles, so lower is better; R squared shows how much of the variation the model explains, closer to 1 "
    "is better. Compare the baseline with the Random Forest and say by how many cycles the error dropped. Then show "
    "the predicted versus actual RUL plot: points close to the diagonal line are good predictions. Mention where "
    "the model is less accurate, usually for engines that are still far from failure. Finally the safety check: "
    "predicting MORE life than the engine really has is the dangerous error, because maintenance would come too "
    "late, so count how many test engines were over-predicted by more than 20 cycles. The 20-cycle limit is our "
    "illustrative choice, not an approved aviation limit."))
rows, cols = 4, 4
tbl = s.shapes.add_table(rows, cols, Inches(0.6), Inches(1.3), Inches(4.6), Inches(1.6)).table
s.shapes[-1].name = "Results table"
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(HERE, "results.json")))
res = R["results"]
hdr = ["Model", "RMSE (cycles)", "MAE (cycles)", "R\u00b2"]
data = [[m, f"{res[m]['RMSE']:.1f}", f"{res[m]['MAE']:.1f}", f"{res[m]['R2']:.2f}"]
        for m in ["Mean RUL (reference)", "Linear Regression", "Random Forest"]]
best = res["Random Forest"]["RMSE"]
vs_lr = (res["Linear Regression"]["RMSE"] - best) / res["Linear Regression"]["RMSE"] * 100
vs_mean = (res["Mean RUL (reference)"]["RMSE"] - best) / res["Mean RUL (reference)"]["RMSE"] * 100
widths = [2.0, 0.95, 0.95, 0.7]
for j, wd in enumerate(widths):
    tbl.columns[j].width = Inches(wd)
for i in range(rows):
    tbl.rows[i].height = Inches(0.5 if i == 0 else 0.4)
for r in range(rows):
    for c in range(cols):
        cell = tbl.cell(r, c)
        val_ = hdr[c] if r == 0 else data[r - 1][c]
        cell.text = ""
        cell.margin_left = cell.margin_right = Inches(0.08)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        p = cell.text_frame.paragraphs[0]
        p.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER
        run = p.add_run(); run.text = val_
        run.font.name = FONT; run.font.size = Pt(13 if r == 0 else 14)
        is_best = r == rows - 1
        run.font.bold = r == 0 or c == 0 or is_best
        run.font.color.rgb = WHITE if r == 0 else (NAVY if is_best else INK)
        cell.fill.solid()
        if r == 0:
            cell.fill.fore_color.rgb = NAVY
        elif is_best:
            cell.fill.fore_color.rgb = YTINT
        else:
            cell.fill.fore_color.rgb = TINT if c == 0 else WHITE
kf = box(s, 0.6, 3.35, 2.2, 1.2, fill=YTINT, name="Key finding box")
shape_text(kf, [[("Best: Random Forest", {"size": 14, "bold": True, "color": NAVY})],
                [(f"RMSE {vs_mean:.0f}% lower than the reference and {vs_lr:.0f}% lower than Linear Regression",
                  {"size": 12, "color": INK})]],
           anchor=MSO_ANCHOR.TOP, margin=0.12)
sf = box(s, 3.0, 3.35, 2.2, 1.2, fill=TINT, name="Safety box")
shape_text(sf, [[("Safety check", {"size": 14, "bold": True, "color": NAVY})],
                [(f"{R['over20']} of {R['n_test']} test engines over-predicted by more than 20 cycles",
                  {"size": 12, "color": INK})]],
           anchor=MSO_ANCHOR.TOP, margin=0.12)
pic = s.shapes.add_picture(os.path.join(HERE, "rf_pred_vs_true.png"), Inches(5.45), Inches(1.3), height=Inches(3.25))
pic.name = "Predicted vs true RUL plot"
text_box(s, 5.45, 4.58, 3.95, 0.3, [[("NASA C-MAPSS FD001, 100 test engines, last cycle of each",
                                        {"size": 10, "italic": True, "color": MUTED})]])
rf_, lr_, mn_ = res["Random Forest"], res["Linear Regression"], res["Mean RUL (reference)"]
s.notes_slide.notes_text_frame.text = (
    f"(~60 s) These are our results on the 100 NASA test engines. RMSE and MAE are the average error in cycles, "
    f"so lower is better. Just predicting the average life gives an RMSE of {mn_['RMSE']:.0f} cycles. "
    f"Linear Regression brings it down to {lr_['RMSE']:.1f}, and the Random Forest is best with {rf_['RMSE']:.1f} "
    f"cycles RMSE and {rf_['MAE']:.1f} cycles MAE. That is {vs_mean:.0f}% better than the reference and "
    f"{vs_lr:.0f}% better than Linear Regression. R squared of {rf_['R2']:.2f} means the model explains about "
    f"{rf_['R2']*100:.0f}% of the variation in remaining life. In the plot, each dot is one test engine; dots on "
    f"the yellow line are perfect. Close to failure, on the left, the predictions are very accurate, which is "
    f"exactly when it matters. Far from failure the spread is wider, and the model never predicts above about "
    f"125 because of the cap. Safety check: {R['over20']} of {R['n_test']} engines were over-predicted by more "
    f"than 20 cycles; over-prediction is the dangerous error because maintenance would come too late. The 20-cycle "
    f"limit is our own illustrative choice, not an approved aviation limit. The most important sensor was "
    f"{list(R['top5'])[0]}, the LPT outlet temperature.")

# =====================================================================
# 10  Conclusion and future work
s = content_slide("Conclusion and Future Work", (
    "(~50 s) To conclude: engine sensor data contains enough information to estimate the remaining useful life, "
    "careful data preparation is as important as the choice of model, and an RUL prediction lets maintenance move "
    "from fixed intervals to the real condition of each engine. It is decision support only: it does not replace "
    "the approved maintenance programme. In future we would try deep learning models such as "
    "LSTM that read the whole time sequence, test on the harder subsets FD002 to FD004 with several operating "
    "conditions, add uncertainty ranges to the prediction, and connect the model to a digital twin of the engine."))
cc = box(s, 0.6, 1.35, 4.25, 3.2, fill=NAVY, name="Conclusions")
shape_text(cc, [[("Conclusions", {"size": 18, "bold": True, "color": YELLOW})],
                [("\u2022  Random Forest predicted RUL with about 20 cycles RMSE from sensor data alone", {"color": WHITE})],
                [("\u2022  Data preparation matters as much as the model", {"color": WHITE})],
                [("\u2022  RUL supports condition-based instead of fixed-interval maintenance", {"color": WHITE})],
                [("\u2022  Decision support only: approved maintenance programmes still apply", {"color": WHITE})]],
           size=14, anchor=MSO_ANCHOR.TOP, margin=0.22)
fw = box(s, 5.15, 1.35, 4.25, 3.2, fill=TINT, name="Future work")
shape_text(fw, [[("Future work", {"size": 18, "bold": True, "color": NAVY})],
                [("\u2022  Deep learning on sensor time series (LSTM)", {})],
                [("\u2022  Harder subsets FD002\u2013FD004 (several operating conditions)", {})],
                [("\u2022  Prediction intervals to show uncertainty", {})],
                [("\u2022  Link to an engine digital twin", {})]],
           size=14, anchor=MSO_ANCHOR.TOP, margin=0.22)

# =====================================================================
# 11  Team, project management and contributions
s = content_slide("Team, Project Management and Contributions", (
    "(~60 s, about 15 s each) Each member says one sentence on what they did and one on what they learned. "
    "Nandakishor: my contribution was ... and I learned ... "
    "Mohammed Shamil: my contribution was ... and I learned ... "
    "Adharsh: my contribution was ... and I learned ... "
    "Then Adharsh: We split the work into five work packages: scope, data, modelling, evaluation and documentation. "
    "We shared one Colab notebook and keep all evidence in our GitHub portfolio. Our main challenges were a broken "
    "NASA download link, which we solved with NASA's official copy on Zenodo, data leakage, which we avoided by "
    "splitting by engine, and constant sensors, which we removed."))
members = [("Allamparambath Nandakishor", "st87273"), ("Mohammed Shamil Kottakkal", "st84902"),
           ("Adharsh Madathiparambil Ravindran", "st84668")]
for i, (nm, sid) in enumerate(members):
    y = 1.3 + i * 1.13
    c = box(s, 0.6, y, 4.75, 1.0, fill=TINT, name=f"Member {i+1}")
    shape_text(c, [[(nm, {"size": 14, "bold": True, "color": NAVY}), (f"  {sid}", {"size": 11, "color": MUTED})],
                   [("Contribution: ", {"size": 12, "bold": True, "color": INK}),
                    ("[fill in]", {"size": 12, "italic": True, "color": MUTED})],
                   [("Learned: ", {"size": 12, "bold": True, "color": INK}),
                    ("[fill in]", {"size": 12, "italic": True, "color": MUTED})]],
               anchor=MSO_ANCHOR.MIDDLE, margin=0.15)
hw = box(s, 5.6, 1.3, 3.8, 1.6, fill=NAVY, name="How we worked")
shape_text(hw, [[("How we worked", {"size": 15, "bold": True, "color": YELLOW})],
                [("•  5 work packages: scope, data, modelling, evaluation, documentation", {"color": WHITE})],
                [("•  Shared Colab notebook; evidence in GitHub portfolio", {"color": WHITE})],
                [("•  Milestones: interim 05.11 → final 17.12", {"color": WHITE})]],
           size=12, anchor=MSO_ANCHOR.TOP, margin=0.15)
ch_ = box(s, 5.6, 3.05, 3.8, 1.5, fill=YTINT, name="Challenges solved")
shape_text(ch_, [[("Challenges solved", {"size": 15, "bold": True, "color": NAVY})],
                 [("•  NASA link broken → official copy on Zenodo", {})],
                 [("•  Data leakage → split by engine", {})],
                 [("•  Constant sensors → 10 channels removed", {})]],
            size=12, anchor=MSO_ANCHOR.TOP, margin=0.15)

# =====================================================================
# 12  References
s = content_slide("References", (
    "(~10 s) These are our main sources, including the NASA dataset and Saxena's paper. "
    "All figures and code in this presentation are our own work unless a source is shown."))
refs = [
    "Saxena, A., Goebel, K., Simon, D., & Eklund, N. (2008). Damage propagation modeling for aircraft engine "
    "run-to-failure simulation. PHM 2008, IEEE. https://doi.org/10.1109/PHM.2008.4711414",
    "NASA Ames Prognostics Center of Excellence. CMAPSS Jet Engine Simulated Data. https://data.nasa.gov",
    "Pavlyuk, D., & Alomar, I. (2025). Artificial Intelligence Technologies for Aircraft Maintenance: "
    "A Systematic Literature Review.",
    "Breiman, L. (2001). Random forests. Machine Learning, 45(1), 5\u201332. https://doi.org/10.1023/A:1010933404324",
    "Pedregosa, F. et al. (2011). Scikit-learn: Machine learning in Python. Journal of Machine Learning Research, 12, 2825\u20132830.",
]
tb = text_box(s, 0.6, 1.3, 8.8, 3.3, [[(f"[{i+1}]  ", {"bold": True, "color": NAVY}), (r, {})] for i, r in enumerate(refs)],
              size=12)
for p in tb.text_frame.paragraphs:
    p.space_after = Pt(7)
text_box(s, 0.6, 4.55, 8.8, 0.35,
         [[("Figures and code are our own work unless a source is cited (TSI Plagiarism Control Regulations).",
            {"italic": True, "color": MUTED, "size": 11})]])

# =====================================================================
# closing slide: move template closing slide to the end and retitle
sldIdLst.remove(closing_id)
sldIdLst.append(closing_id)
closing = prs.slides[len(prs.slides) - 1]
for ph in closing.placeholders:
    if ph.placeholder_format.idx == 12:
        runs = [r for p in ph.text_frame.paragraphs for r in p.runs]
        runs[0].text = "THANK YOU! QUESTIONS?"
        for r in runs[1:]:
            r.text = ""
closing.notes_slide.notes_text_frame.text = "(~10 s) Thank you for your attention. We are happy to answer questions."

PRESENTER = {1: "Nandakishor", 2: "Nandakishor", 3: "Nandakishor", 4: "Nandakishor",
             5: "Mohammed Shamil", 6: "Mohammed Shamil", 7: "Mohammed Shamil",
             8: "Adharsh", 9: "Adharsh", 10: "Adharsh", 11: "All three", 12: "Adharsh", 13: "Adharsh"}
HANDOVER = {4: ' Handover: "Now Mohammed Shamil will explain the data and our method."',
            7: ' Handover: "Now Adharsh will show how we used the models and what results we got."'}
for n, sl in enumerate(prs.slides, 1):
    tf = sl.notes_slide.notes_text_frame
    tf.text = f"[{PRESENTER[n]}] " + tf.text + HANDOVER.get(n, "")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides))
