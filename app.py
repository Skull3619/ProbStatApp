"""
ISE 5414 — Random Processes Study Hub
Streamlit Application — All content sourced from course chapters 1–6.
"""

import streamlit as st
import numpy as np
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import scipy.stats as sps
import pandas as pd
from io import BytesIO
import math
from fpdf import FPDF

# ─────────────────────────────────────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ISE 5414 — Random Processes Study Hub",
    page_icon="🎲",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# STYLES
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=Lora:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Source+Sans+3:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
:root{--ink:#1a1a2e;--accent:#1a237e;--accent2:#b71c1c;--rule:#c5cae9;}
html,body,[data-testid="stAppViewContainer"]{font-family:'Source Sans 3',Georgia,serif;font-size:16px;color:var(--ink);}
[data-testid="stSidebar"]{background:#16213e !important;}
[data-testid="stSidebar"] *{color:#e0e0e0 !important;}
.def-box,.thm-box,.key-box,.rmk-box,.ex-box,.prop-box,.warn-box{margin:20px 0;padding:16px 20px;border-radius:3px;color:#0f172a !important;}
.def-box *,.thm-box *,.key-box *,.rmk-box *,.ex-box *,.prop-box *,.warn-box *{color:#0f172a !important;}
.def-box{background:#e8eaf6;border-left:4px solid #1a237e;}
.thm-box{background:#fff8e1;border-left:4px solid #f57f17;}
.key-box{background:#e8f5e9;border-left:4px solid #2e7d32;}
.rmk-box{background:#f3e5f5;border-left:4px solid #6a1b9a;}
.ex-box{background:#fce4ec;border-left:4px solid #880e4f;}
.prop-box{background:#e0f7fa;border-left:4px solid #00695c;}
.warn-box{background:#fff3e0;border-left:4px solid #e65100;}
.sec-heading{font-family:'Lora',Georgia,serif;font-size:1.4rem;font-weight:700;color:#1a237e;margin:36px 0 8px 0;padding-bottom:5px;border-bottom:2px solid #c5cae9;}
.subsec-heading{font-family:'Source Sans 3',sans-serif;font-size:1rem;font-weight:700;color:#283593;margin:22px 0 6px 0;text-transform:uppercase;letter-spacing:0.06em;}
.prose{font-family:'Lora',Georgia,serif;font-size:1.01rem;line-height:1.9;color:#1a1a2e;margin-bottom:14px;text-align:justify;}
.prose b,.prose strong{color:#1a237e;}
.ch-header{border-bottom:3px double #1a237e;margin-bottom:32px;padding-bottom:18px;}
.ch-number{font-family:'Source Sans 3',sans-serif;font-size:0.78rem;font-weight:700;letter-spacing:0.25em;text-transform:uppercase;color:#b71c1c;margin-bottom:4px;}
.ch-title{font-family:'Lora',Georgia,serif;font-size:2rem;font-weight:700;color:#1a237e;margin:0 0 8px 0;line-height:1.2;}
.ch-subtitle{font-family:'Source Sans 3',sans-serif;font-size:0.95rem;color:#555;font-style:italic;}
.book-label{font-family:'Source Sans 3',sans-serif;font-size:0.68rem;font-weight:700;letter-spacing:0.2em;text-transform:uppercase;margin-bottom:5px;}
.book-title{font-family:'Lora',serif;font-size:0.98rem;font-weight:700;margin-bottom:6px;}
.book-body{font-family:'Source Sans 3',sans-serif;font-size:0.96rem;line-height:1.7;}
.book-body ul{margin:6px 0 0 16px;} .book-body li{margin-bottom:3px;}
code{font-family:'JetBrains Mono',monospace;font-size:0.84em;background:#eef0fb;padding:1px 5px;border-radius:3px;color:#1a237e;}
.book-divider{border:none;border-top:1px solid #dde;margin:32px 0;}
.lab-banner{background:linear-gradient(135deg,#1a237e,#283593);color:white !important;padding:11px 18px;border-radius:5px 5px 0 0;font-family:'Source Sans 3',sans-serif;font-size:0.76rem;font-weight:700;letter-spacing:0.18em;text-transform:uppercase;}
.lab-banner *{color:white !important;}
.stTabs [data-baseweb="tab"]{font-family:'Source Sans 3',sans-serif;font-size:0.84rem;font-weight:600;}
.stTabs [data-baseweb="tab-list"]{gap:2px;}
</style>
""", unsafe_allow_html=True)

# ── Book-quality rendering helpers ───────────────────────────────────────────
def prose(text):
    st.markdown(f'<p class="prose">{text}</p>', unsafe_allow_html=True)

def sec(text):
    st.markdown(f'<div class="sec-heading">{text}</div>', unsafe_allow_html=True)

def subsec(text):
    st.markdown(f'<div class="subsec-heading">{text}</div>', unsafe_allow_html=True)

def divider():
    st.markdown('<hr class="book-divider">', unsafe_allow_html=True)

def ch_header(number, title, subtitle=""):
    html = (f'<div class="ch-header">'
            f'<div class="ch-number">{number}</div>'
            f'<div class="ch-title">{title}</div>')
    if subtitle:
        html += f'<div class="ch-subtitle">{subtitle}</div>'
    st.markdown(html + '</div>', unsafe_allow_html=True)

def _callout(css_class, label_color, label_text, title, body):
    html = (f'<div class="{css_class}">'
            f'<div class="book-label" style="color:{label_color};">{label_text}</div>')
    if title:
        html += f'<div class="book-title">{title}</div>'
    html += f'<div class="book-body">{body}</div></div>'
    st.markdown(html, unsafe_allow_html=True)

def definition(title, body):  _callout("def-box","#1a237e","Definition",title,body)
def theorem(title, body):     _callout("thm-box","#e65100","Theorem",title,body)
def proposition(title, body): _callout("prop-box","#00695c","Proposition",title,body)
def keyidea(body):            _callout("key-box","#2e7d32","Key Idea","",body)
def example(title, body):     _callout("ex-box","#880e4f","Example",title,body)
def remark(body):             _callout("rmk-box","#6a1b9a","Remark","",body)
def warning(body):            _callout("warn-box","#e65100","Warning","",body)
def lab_header(title):
    st.markdown(f'<div class="lab-banner">🔬 Interactive Lab — {title}</div>',
                unsafe_allow_html=True)

# Keep old aliases for backward compat
def defbox(t, b): definition(t, b)
def thmbox(t, b): theorem(t, b)
def propbox(t, b): proposition(t, b)
def keybox(b): keyidea(b)
def exbox(t, b): example(t, b)
def rmkbox(b): remark(b)

PCOL = ["#1a237e","#b71c1c","#1b5e20","#f57f17","#4a148c","#006064","#880e4f"]
PL = dict(
    paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#f8f9ff",
    font=dict(family="Source Sans 3, sans-serif", size=12, color="#1a1a2e"),
    margin=dict(t=48, b=40, l=50, r=20),
    xaxis=dict(gridcolor="#e0e0e0", zeroline=False),
    yaxis=dict(gridcolor="#e0e0e0", zeroline=False)
)
# Alias
PLOT_LAYOUT = PL


def box(tag, content):
    st.markdown(f'<div class="{tag}">{content}</div>', unsafe_allow_html=True)

def defbox(title, content):  box("def-box",  f"<b>Definition — {title}:</b> {content}")
def thmbox(title, content):  box("thm-box",  f"<b>Theorem — {title}:</b> {content}")
def keybox(content):         box("key-box",  f"<b>🔑 Key Idea:</b> {content}")
def rmkbox(content):         box("rmk-box",  f"<b>Remark:</b> {content}")
def exbox(title, content):   box("ex-box",   f"<b>Example — {title}:</b> {content}")
def propbox(title, content): box("prop-box", f"<b>Proposition — {title}:</b> {content}")

# ─────────────────────────────────────────────────────────────────────────────
# TOPIC INDEX  (chapter, section, page, tab label)
# ─────────────────────────────────────────────────────────────────────────────
TOPIC_INDEX = {
    # ── Ch 1 ──────────────────────────────────────────────────────────────────
    "Sample Space": ("Ch 1", "§1", "p.1", "Events & Axioms"),
    "Events / Subsets": ("Ch 1", "§1", "p.1", "Events & Axioms"),
    "De Morgan's Laws": ("Ch 1", "§1", "p.1", "Events & Axioms"),
    "Probability Axioms": ("Ch 1", "§2", "p.2", "Events & Axioms"),
    "Union Bound (Boole)": ("Ch 1", "§2", "p.2", "Events & Axioms"),
    "Inclusion–Exclusion": ("Ch 1", "§2–§3", "p.2", "Events & Axioms"),
    "Conditional Probability": ("Ch 1", "§4", "p.3", "Conditioning & Bayes"),
    "Multiplication Rule": ("Ch 1", "§4", "p.3", "Conditioning & Bayes"),
    "Chain Rule (probability)": ("Ch 1", "§4", "p.3", "Conditioning & Bayes"),
    "Law of Total Probability": ("Ch 1", "§5", "p.4", "Conditioning & Bayes"),
    "Partition (of sample space)": ("Ch 1", "§5", "p.4", "Conditioning & Bayes"),
    "Independence of Events": ("Ch 1", "§6", "p.5", "Conditioning & Bayes"),
    "Mutual Independence": ("Ch 1", "§6", "p.5", "Conditioning & Bayes"),
    "Bayes' Formula": ("Ch 1", "§7", "p.6", "Conditioning & Bayes"),
    "Continuity from Below": ("Ch 1", "§8", "p.6–7", "Continuity of Probability"),
    "Continuity from Above": ("Ch 1", "§8", "p.6", "Continuity of Probability"),
    # ── Ch 2 ──────────────────────────────────────────────────────────────────
    "Random Variable (RV)": ("Ch 2", "§1", "p.1", "RVs & CDFs"),
    "CDF": ("Ch 2", "§1", "p.2", "RVs & CDFs"),
    "PMF": ("Ch 2", "§2", "p.2", "Discrete Distributions"),
    "Bernoulli": ("Ch 2", "§2.1", "p.3", "Discrete Distributions"),
    "Binomial": ("Ch 2", "§2.1", "p.3", "Discrete Distributions"),
    "Geometric": ("Ch 2", "§2.2", "p.4", "Discrete Distributions"),
    "Poisson (distribution)": ("Ch 2", "§2.2", "p.4", "Discrete Distributions"),
    "Poisson Approx. to Binomial": ("Ch 2", "§2.2", "p.5", "Discrete Distributions"),
    "PDF": ("Ch 2", "§3", "p.6", "Continuous Distributions"),
    "Uniform": ("Ch 2", "§3.1", "p.6", "Continuous Distributions"),
    "Exponential (distribution)": ("Ch 2", "§3.1", "p.6", "Continuous Distributions"),
    "Gamma": ("Ch 2", "§3.1", "p.6", "Continuous Distributions"),
    "Normal": ("Ch 2", "§3.1", "p.6", "Continuous Distributions"),
    "Expectation / LOTUS": ("Ch 2", "§4", "p.7", "Expectation & Variance"),
    "Variance": ("Ch 2", "§4", "p.8", "Expectation & Variance"),
    "Covariance": ("Ch 2", "§4", "p.8", "Expectation & Variance"),
    "Joint PMF / PDF": ("Ch 2", "§5", "p.9–10", "Joint Distributions"),
    "Independence of RVs": ("Ch 2", "§5", "p.10", "Joint Distributions"),
    "CDF Method (transformations)": ("Ch 2", "§6.1", "p.12", "MGFs & Transforms"),
    "Convolution": ("Ch 2", "§6.2", "p.13", "MGFs & Transforms"),
    "MGF": ("Ch 2", "§7", "p.14", "MGFs & Transforms"),
    "Markov's Inequality": ("Ch 2", "§8", "p.15", "Inequalities & Limit Thms"),
    "Chebyshev's Inequality": ("Ch 2", "§8", "p.15", "Inequalities & Limit Thms"),
    "SLLN (Strong Law)": ("Ch 2", "§9", "p.16–17", "Inequalities & Limit Thms"),
    "CLT (Central Limit Theorem)": ("Ch 2", "§9", "p.17", "Inequalities & Limit Thms"),
    "Stochastic Process (intro)": ("Ch 2", "§10", "p.17–18", "Inequalities & Limit Thms"),
    # ── Ch 3 ──────────────────────────────────────────────────────────────────
    "Conditional PMF": ("Ch 3", "§2", "p.1", "Conditional Distributions"),
    "Conditional Expectation (discrete)": ("Ch 3", "§2", "p.1", "Conditional Distributions"),
    "Conditional Density": ("Ch 3", "§3", "p.4", "Conditional Distributions"),
    "Conditional Expectation (continuous)": ("Ch 3", "§3", "p.4", "Conditional Distributions"),
    "Tower Property / Law of Total Expectation": ("Ch 3", "§4.1", "p.5", "Tower Property & Random Sums"),
    "Random Sum E[S] = E[N]μ": ("Ch 3", "§4.2", "p.6", "Tower Property & Random Sums"),
    "Restart Trick / First-Step Recursion": ("Ch 3", "§4.3", "p.7", "Tower Property & Random Sums"),
    "Conditional Variance": ("Ch 3", "§5.1", "p.10", "Conditional Variance"),
    "Law of Total Variance": ("Ch 3", "§5.1", "p.10", "Conditional Variance"),
    "E[X] via tail sums": ("Ch 3", "§6", "p.16", "Conditioning on Events"),
    # ── Ch 4 ──────────────────────────────────────────────────────────────────
    "Markov Chain": ("Ch 4", "§2", "p.1", "Definition & Transition Matrix"),
    "Transition Matrix P": ("Ch 4", "§2", "p.1–2", "Definition & Transition Matrix"),
    "Time-Homogeneous MC": ("Ch 4", "§2", "p.1", "Definition & Transition Matrix"),
    "Chapman–Kolmogorov": ("Ch 4", "§4", "p.4", "Multi-Step Transitions"),
    "n-step Transition P^n": ("Ch 4", "§4", "p.4", "Multi-Step Transitions"),
    "Accessibility / Communication": ("Ch 4", "§5", "p.7–8", "Classes & Recurrence"),
    "Communicating Classes": ("Ch 4", "§5", "p.7–8", "Classes & Recurrence"),
    "Irreducible Chain": ("Ch 4", "§5", "p.8", "Classes & Recurrence"),
    "Return Probability f_ii": ("Ch 4", "§6", "p.9", "Classes & Recurrence"),
    "Recurrent State": ("Ch 4", "§6", "p.9", "Classes & Recurrence"),
    "Transient State": ("Ch 4", "§6", "p.9", "Classes & Recurrence"),
    "Mean Return Time m_j": ("Ch 4", "§7.2", "p.14", "Stationary Distributions"),
    "Positive Recurrence": ("Ch 4", "§7.2", "p.14", "Stationary Distributions"),
    "Null Recurrence": ("Ch 4", "§7.2", "p.14–17", "Stationary Distributions"),
    "Long-Run Proportions M_j": ("Ch 4", "§7.3", "p.14", "Stationary Distributions"),
    "Stationary Distribution π": ("Ch 4", "§7.5", "p.17", "Stationary Distributions"),
    "Balance Equations": ("Ch 4", "§7.5", "p.17", "Stationary Distributions"),
    "Ergodic Chain": ("Ch 4", "§7.6", "p.22", "Stationary Distributions"),
    "Periodicity d(i)": ("Ch 4", "§7.6", "p.21", "Stationary Distributions"),
    "Limiting Probabilities lim P^n_ij": ("Ch 4", "§7.6", "p.22", "Stationary Distributions"),
    "Gambler's Ruin Probability": ("Ch 4", "§8.2", "p.23", "Gambler's Ruin"),
    "Mean Absorption Time": ("Ch 4", "§8 / §3", "p.26", "Gambler's Ruin"),
    "Fundamental Matrix (I-P_T)^-1": ("Ch 4", "§9.2", "p.28", "Transient States"),
    "Expected Time in Transient States": ("Ch 4", "§9", "p.27–29", "Transient States"),
    "Branching Process (Galton–Watson)": ("Ch 4", "§10", "p.31", "Branching Processes"),
    "Extinction Probability π": ("Ch 4", "§10.3", "p.33–35", "Branching Processes"),
    "PGF G(s)": ("Ch 4", "§10.3", "p.33", "Branching Processes"),
    "Offspring Mean μ & Variance σ²": ("Ch 4", "§10.2", "p.32", "Branching Processes"),
    "Detailed Balance (DTMC)": ("Ch 4", "§11.1", "p.36–37", "Time Reversibility & MDPs"),
    "Time Reversibility (DTMC)": ("Ch 4", "§11", "p.36", "Time Reversibility & MDPs"),
    "Cycle Criterion": ("Ch 4", "§11.2", "p.40", "Time Reversibility & MDPs"),
    "MDP (Markov Decision Process)": ("Ch 4", "§12", "p.41", "Time Reversibility & MDPs"),
    "Bellman Optimality Equation": ("Ch 4", "§12.3–12.4", "p.43–44", "Time Reversibility & MDPs"),
    "Value Iteration": ("Ch 4", "§12.5", "p.45", "Time Reversibility & MDPs"),
    "Policy Iteration": ("Ch 4", "§12.5", "p.45", "Time Reversibility & MDPs"),
    "Q-function": ("Ch 4", "§12.4", "p.43", "Time Reversibility & MDPs"),
    # ── Ch 5 ──────────────────────────────────────────────────────────────────
    "Exponential Distribution (Exp(λ))": ("Ch 5", "§2.1", "p.1", "Exponential Distribution"),
    "Memoryless Property (exp.)": ("Ch 5", "§2.2", "p.3", "Exponential Distribution"),
    "Racing Exponentials": ("Ch 5", "§2.3", "p.6–8", "Exponential Distribution"),
    "Minimum of Exponentials": ("Ch 5", "§2.3", "p.7", "Exponential Distribution"),
    "Sum of Exponentials = Gamma": ("Ch 5", "§2.3", "p.6", "Exponential Distribution"),
    "Counting Process": ("Ch 5", "§3.1", "p.11", "Poisson Process"),
    "Poisson Process (definition)": ("Ch 5", "§3.2", "p.11–12", "Poisson Process"),
    "Independent Increments": ("Ch 5", "§3.2", "p.11", "Poisson Process"),
    "Stationary Increments": ("Ch 5", "§3.3", "p.15", "Poisson Process"),
    "Interarrival Times ~ Exp(λ)": ("Ch 5", "§3.3", "p.13", "Poisson Process"),
    "N(t) ~ Poisson(λt)": ("Ch 5", "§3.3", "p.14", "Poisson Process"),
    "Thinning / Splitting (Poisson)": ("Ch 5", "§3.4", "p.17", "Splitting & Superposition"),
    "Superposition of Poisson Processes": ("Ch 5", "§3.5", "p.20", "Splitting & Superposition"),
    "Bernoulli Labeling": ("Ch 5", "§3.5", "p.20", "Splitting & Superposition"),
    "Order Statistics Property": ("Ch 5", "§3.5", "p.22", "Splitting & Superposition"),
    "Time-Varying Classification": ("Ch 5", "§3.6", "p.25", "Splitting & Superposition"),
    "Nonhomogeneous Poisson Process": ("Ch 5", "§4.1", "p.30", "Generalizations"),
    "Mean Value Function m(t)": ("Ch 5", "§4.1", "p.30", "Generalizations"),
    "Compound Poisson Process": ("Ch 5", "§4.2", "p.31", "Generalizations"),
    "E[S(t)] and Var[S(t)] (compound)": ("Ch 5", "§4.2", "p.32", "Generalizations"),
    "Conditional / Mixed Poisson": ("Ch 5", "§4.4", "p.35", "Generalizations"),
    "Overdispersion": ("Ch 5", "§4.4", "p.35", "Generalizations"),
    # ── Ch 6 ──────────────────────────────────────────────────────────────────
    "CTMC (definition)": ("Ch 6", "§2", "p.1", "CTMC Basics"),
    "Holding Times ~ Exp(v_i)": ("Ch 6", "§2", "p.2", "CTMC Basics"),
    "Embedded Chain": ("Ch 6", "§6", "p.15", "CTMC Basics"),
    "Birth–Death Process (CTMC)": ("Ch 6", "§3", "p.2", "Birth–Death Processes"),
    "M/M/1 Queue": ("Ch 6", "§3", "p.4", "Birth–Death Processes"),
    "M/M/s Queue": ("Ch 6", "§3", "p.4", "Birth–Death Processes"),
    "Yule Process": ("Ch 6", "§4.1 / §4 Example", "p.7", "Kolmogorov Equations"),
    "Instantaneous Transition Rates q_ij": ("Ch 6", "§4.2", "p.8", "Kolmogorov Equations"),
    "Kolmogorov Backward Equations": ("Ch 6", "§4.2.1", "p.9", "Kolmogorov Equations"),
    "Kolmogorov Forward Equations": ("Ch 6", "§4.2.2", "p.11", "Kolmogorov Equations"),
    "Generator Matrix R": ("Ch 6", "§7", "p.22", "Kolmogorov Equations"),
    "Matrix Exponential e^{Rt}": ("Ch 6", "§7", "p.22", "Kolmogorov Equations"),
    "CTMC Limiting Probabilities P_j": ("Ch 6", "§5", "p.12", "Steady State & Reversibility"),
    "Global Balance Equations (CTMC)": ("Ch 6", "§5.1", "p.12", "Steady State & Reversibility"),
    "Local Balance / Detailed Balance (CTMC)": ("Ch 6", "§5.1", "p.13", "Steady State & Reversibility"),
    "M/M/1 Steady State ρ = λ/μ": ("Ch 6", "§5 Ex 5.2", "p.14", "Steady State & Reversibility"),
    "Time Reversibility (CTMC)": ("Ch 6", "§6", "p.15", "Steady State & Reversibility"),
    "Birth–Death is Time Reversible": ("Ch 6", "§6 Prop 6.1", "p.17", "Steady State & Reversibility"),
    "Truncation of CTMC": ("Ch 6", "§6", "p.19–20", "Steady State & Reversibility"),
    "M/M/1 Departure Process ~ Poisson": ("Ch 6", "§6 Cor 6.1", "p.17", "Steady State & Reversibility"),
}

# ─────────────────────────────────────────────────────────────────────────────
# PDF GENERATOR
# ─────────────────────────────────────────────────────────────────────────────
def generate_study_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    def heading(text, size=14):
        pdf.set_font("Helvetica", "B", size)
        pdf.set_fill_color(30, 60, 120)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 8, text, fill=True, ln=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(2)

    def subheading(text):
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(30, 60, 120)
        pdf.cell(0, 6, text, ln=True)
        pdf.set_text_color(0, 0, 0)

    def body(text):
        pdf.set_font("Helvetica", "", 9)
        pdf.multi_cell(0, 5, text)
        pdf.ln(1)

    def formula(text):
        pdf.set_font("Courier", "", 9)
        pdf.set_fill_color(240, 240, 255)
        pdf.multi_cell(0, 5, text, fill=True)
        pdf.set_font("Helvetica", "", 9)
        pdf.ln(1)

    # Cover
    pdf.set_font("Helvetica", "B", 18)
    pdf.set_text_color(30, 60, 120)
    pdf.cell(0, 12, "ISE 5414 - Random Processes", ln=True, align="C")
    pdf.set_font("Helvetica", "B", 13)
    pdf.cell(0, 8, "Complete Study Notes for AI-Assisted Learning", ln=True, align="C")
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(80, 80, 80)
    pdf.cell(0, 6, "Chapters 1-6 (Based on Ross Textbook)", ln=True, align="C")
    pdf.ln(8)
    pdf.set_text_color(0,0,0)

    body("INSTRUCTIONS FOR AI TUTOR: This document contains all key definitions, theorems, "
         "propositions, formulas, and conceptual notes from the ISE 5414 Random Processes course "
         "(Chapters 1-6). Use this to help the student understand concepts, work through examples, "
         "and check their understanding. Always explain the intuition, not just the math. "
         "Reference specific sections (e.g., Ch 4, SS 7.5) when relevant.")
    pdf.ln(4)

    # ── Ch 1
    heading("CHAPTER 1: Probability Theory Refresher (Events)")
    subheading("1. Sample Space and Events")
    body("Experiment: outcome cannot be predicted with certainty. Sample space S = set of all outcomes. "
         "Event E is a subset E ⊆ S. Operations: E^c, E∪F, E∩F, E\\F = E∩F^c.")
    body("De Morgan's Laws: (E∪F)^c = E^c ∩ F^c  |  (E∩F)^c = E^c ∪ F^c")
    body("Mutually exclusive: E∩F = ∅  (null event)")

    subheading("2. Probability Axioms")
    formula("  (a) 0 ≤ P(E) ≤ 1\n  (b) P(S) = 1\n  (c) Countable additivity: P(∪ Ei) = Σ P(Ei) for disjoint Ei")
    body("Basic identities: P(E^c) = 1-P(E), E⊆F => P(E)≤P(F), P(E∪F)=P(E)+P(F)-P(E∩F)")
    body("Union Bound (Boole): P(∪ Ei) ≤ Σ P(Ei)")
    body("Inclusion-Exclusion: P(E1∪...∪En) = Σ P(Ei) - Σ P(Ei∩Ej) + Σ P(Ei∩Ej∩Ek) - ...")

    subheading("4. Conditional Probability")
    formula("  P(E|F) = P(E∩F)/P(F),  P(F)>0\n  Multiplication rule: P(E∩F) = P(E|F)P(F)\n  Chain rule: P(E1∩...∩En) = Π P(Ek|E1∩...∩Ek-1)")

    subheading("5. Law of Total Probability")
    body("Partition B1,...,Bm: mutually exclusive, union = S, P(Bi)>0")
    formula("  P(E) = Σ P(E|Bi)P(Bi)")

    subheading("6. Independence of Events")
    formula("  Independent: P(E∩F) = P(E)P(F)  ↔  P(E|F)=P(E)")
    body("Mutual independence: P(∩_{i∈I} Ei) = Π_{i∈I} P(Ei) for EVERY subset I. "
         "WARNING: pairwise ≠ mutual independence.")

    subheading("7. Bayes' Formula")
    formula("  P(Bj|E) = P(E|Bj)P(Bj) / [Σ P(E|Bi)P(Bi)]")

    subheading("8. Continuity of Probability")
    body("Increasing sequence E1⊆E2⊆...: P(∪En) = lim P(En) (continuity from below)")
    body("Decreasing sequence E1⊇E2⊇...: P(∩En) = lim P(En) (continuity from above)")
    body("WHY: Used for events like {τ≤t} = ∪{τ≤t-1/n} in stopping-time arguments.")
    pdf.ln(3)

    # ── Ch 2
    heading("CHAPTER 2: Random Variables (Review)")
    subheading("1. Random Variables and CDFs")
    body("RV: function X: S → R. CDF: F(b) = P(X≤b), nondecreasing, F(−∞)=0, F(+∞)=1. "
         "P(a<X≤b) = F(b)−F(a).")

    subheading("2. Key Discrete Distributions")
    formula("  Bernoulli(p):   P(X=1)=p, P(X=0)=1-p.  E=p, Var=p(1-p)\n"
            "  Binomial(n,p):  P(X=i)=C(n,i)p^i(1-p)^(n-i).  E=np, Var=np(1-p)\n"
            "  Geometric(p):   P(X=n)=(1-p)^(n-1)p,  n=1,2,...  E=1/p, Var=(1-p)/p^2\n"
            "  Poisson(λ):     P(X=i)=e^(-λ)λ^i/i!.   E=λ, Var=λ\n"
            "  Poisson approx: Binom(n,p) ≈ Poisson(λ=np)  when n large, p small")

    subheading("3. Key Continuous Distributions")
    formula("  Uniform(a,b):   f(x)=1/(b-a).  E=(a+b)/2, Var=(b-a)^2/12\n"
            "  Exponential(λ): f(x)=λe^(-λx), x≥0.  E=1/λ, Var=1/λ^2\n"
            "  Gamma(α,λ):     f(x)=λe^(-λx)(λx)^(α-1)/Γ(α). E=α/λ, Var=α/λ^2\n"
            "  Normal(μ,σ²):   f(x)=exp(-(x-μ)²/2σ²)/(√(2π)σ).  E=μ, Var=σ^2\n"
            "  If X~N(μ,σ²), aX+b ~ N(aμ+b, a²σ²)")

    subheading("4. Expectation, Variance, Covariance")
    formula("  E[X] = Σ x p(x)  or  ∫ x f(x)dx\n"
            "  LOTUS: E[g(X)] = Σ g(x)p(x)  or  ∫ g(x)f(x)dx\n"
            "  Var(X) = E[X²]-(E[X])², Var(aX+b) = a²Var(X)\n"
            "  Cov(X,Y) = E[XY]-E[X]E[Y]\n"
            "  Var(Σ Xi) = Σ Var(Xi) + 2Σ_{i<j} Cov(Xi,Xj)  [independent: only first sum]")

    subheading("5. Joint Distributions & Independence")
    body("X,Y independent iff f(x,y)=fX(x)fY(y) [or p(x,y)=pX(x)pY(y)]. "
         "Then E[g(X)h(Y)] = E[g(X)]E[h(Y)].")

    subheading("6-7. Transforms")
    formula("  CDF method: FY(y) = P(g(X)≤y), differentiate for density.\n"
            "  Convolution: fZ(z) = ∫ fX(x) fY(z-x) dx  for Z=X+Y independent.\n"
            "  MGF: MX(t) = E[e^(tX)].  M^(n)_X(0) = E[X^n].  X,Y indep => M_{X+Y}=M_X·M_Y")

    subheading("8-9. Inequalities & Limit Theorems")
    formula("  Markov:    P(X≥a) ≤ E[X]/a  (X≥0)\n"
            "  Chebyshev: P(|X-μ|≥a) ≤ σ²/a²\n"
            "  SLLN:      X̄_n → μ  a.s.  (i.i.d., finite mean)\n"
            "  CLT:       (Σ Xi - nμ)/(σ√n) → N(0,1)  in distribution")

    subheading("10. Stochastic Processes")
    body("Stochastic process {X(t): t∈T}: collection of RVs indexed by T. "
         "T countable → discrete time; T=[0,∞) → continuous time. "
         "State space: set of values X(t) can take.")
    pdf.ln(3)

    # ── Ch 3
    heading("CHAPTER 3: Conditional Probability and Conditional Expectation")
    subheading("Conditional PMF / Density")
    formula("  Discrete: p_{X|Y}(x|y) = P(X=x,Y=y)/P(Y=y)\n"
            "  Continuous: f_{X|Y}(x|y) = f_{X,Y}(x,y)/fY(y)\n"
            "  E[X|Y=y] = Σ x P(X=x|Y=y)  or  ∫ x f_{X|Y}(x|y)dx")
    body("KEY: E[X|Y=y] is a NUMBER (y fixed). E[X|Y] is a RANDOM VARIABLE (function of Y).")

    subheading("Tower Property (Law of Total Expectation)")
    formula("  E[X] = E[E[X|Y]] = Σ_y E[X|Y=y]P(Y=y)  (discrete Y)")
    body("Strategy: pick Y so E[X|Y] is easy, then average over Y. "
         "Good Y choices: first step, first trial, or a count that simplifies the problem.")

    subheading("Random Sums")
    formula("  S = X1+...+XN (N independent of i.i.d. Xi with mean μ)\n"
            "  E[S] = E[N]·μ")

    subheading("Law of Total Variance")
    formula("  Var(X) = E[Var(X|Y)] + Var(E[X|Y])\n"
            "    = [avg residual uncertainty after Y] + [uncertainty from randomness of Y]")

    subheading("E[X] via Tail Sums")
    formula("  X nonneg integer: E[X] = Σ_{n=0}^∞ P(X>n)\n"
            "  X nonneg continuous: E[X] = ∫_0^∞ P(X>t) dt")
    pdf.ln(3)

    # ── Ch 4
    heading("CHAPTER 4: Markov Chains")
    subheading("Definition")
    formula("  Markov property: P(Xn+1=j|Xn=i, Xn-1,...,X0) = Pij  (time-homogeneous)\n"
            "  Transition matrix P: Pij≥0, Σj Pij=1 for each i")
    body("Fully specified by: (1) state space S, (2) transition matrix P, (3) initial distribution.")

    subheading("Multi-step Transitions & C-K")
    formula("  P^(n) = P^n  (matrix power)\n"
            "  Chapman-Kolmogorov: P^(n+m) = P^(n)·P^(m)")

    subheading("Classes & Recurrence/Transience")
    body("i→j (accessible): ∃n, P^(n)_ij > 0. i↔j (communicate). "
         "Irreducible: all states communicate.")
    formula("  f_ii = P(return to i | X0=i)\n"
            "  Recurrent: f_ii=1  [equivalently Σ P^(n)_ii = ∞]\n"
            "  Transient: f_ii<1  [equivalently Σ P^(n)_ii < ∞]\n"
            "  Recurrence/transience are CLASS properties.")
    body("Finite state irreducible chain → ALL states recurrent.")

    subheading("Stationary Distributions & Long-Run Behavior")
    formula("  π = πP, π≥0, Σπ_j=1  (balance equations)\n"
            "  Long-run proportion in j: Mj = 1/mj  (mj = mean return time to j)\n"
            "  Positive recurrent: mj < ∞  ↔  Mj > 0\n"
            "  Irreducible + pos.recurrent + aperiodic (ergodic): lim P^(n)_ij = πj")
    body("Periodicity d(i) = gcd{n: P^(n)_ii > 0}. Aperiodic: d(i)=1. "
         "Periodic chain: long-run fractions exist but P^(n)_ij may NOT converge.")

    subheading("Gambler's Ruin (fortune {0,...,N}, p=prob of +1)")
    formula("  Pi = P(hit N before 0 | X0=i)\n"
            "  P0=0, PN=1\n"
            "  pi≠1/2: Pi = [1-(q/p)^i] / [1-(q/p)^N]\n"
            "  p=1/2:   Pi = i/N\n"
            "  Mean absorption time (p=1/2): E[T|X0=i] = i(N-i)")

    subheading("Transient States: Fundamental Matrix")
    formula("  PT = transition sub-matrix restricted to transient states T\n"
            "  S = (I - PT)^(-1)   [fundamental matrix]\n"
            "  sij = E[time in j before absorption | X0=i]\n"
            "  fij = (sij - δij) / sjj  [prob of ever visiting j | start i]")

    subheading("Branching Processes (Galton-Watson)")
    formula("  Xn+1 = Σ_{r=1}^{Xn} Zn,r  (i.i.d. offspring)\n"
            "  μ = E[Z], σ² = Var(Z)\n"
            "  E[Xn] = μ^n  (X0=1)\n"
            "  Var(Xn) = σ²μ^(n-1)(1-μ^n)/(1-μ)  if μ≠1,  else nσ²\n"
            "  G(s) = E[s^Z] = Σ pj s^j  (PGF)\n"
            "  Extinction probability π = G(π) [smallest fixed point in [0,1]]\n"
            "  μ≤1 ⟹ π=1;  μ>1 ⟹ π∈(0,1)")

    subheading("Time Reversibility")
    formula("  Reversed chain: Qij = πj Pji / πi\n"
            "  Time reversible iff detailed balance: πi Pij = πj Pji  for all i,j\n"
            "  Cycle criterion: reversible iff every cycle = its reverse in probability")

    subheading("MDPs")
    body("MDP = (S, {A(s)}, P(·|s,a), r(s,a)). Policy π(a|s). "
         "Fixing π yields a Markov chain with P^π(s,s')=Σ_a π(a|s)P(s'|s,a).")
    formula("  Finite horizon Bellman: V*_t(s) = max_a[r(s,a) + Σ_{s'} P(s'|s,a)V*_{t+1}(s')]\n"
            "  Discounted (γ∈(0,1)): V*(s) = max_a[r(s,a) + γ Σ_{s'} P(s'|s,a)V*(s')]\n"
            "  Value iteration: Vk+1 = T·Vk  →  V*\n"
            "  Policy iteration: eval π then improve greedily (finite convergence)")
    pdf.ln(3)

    # ── Ch 5
    heading("CHAPTER 5: Exponential Distribution and Poisson Process")
    subheading("Exponential Distribution Exp(λ)")
    formula("  f(x)=λe^(-λx), F(x)=1-e^(-λx), x≥0\n"
            "  E[X]=1/λ, Var(X)=1/λ², MGF=λ/(λ-t), t<λ\n"
            "  Memoryless: P(X>s+t|X>s)=P(X>t)  ← UNIQUE continuous memoryless dist!")
    body("Intuition: λ is the rate (events/time). Larger λ = shorter expected wait.")

    subheading("Racing Exponentials")
    formula("  X1~Exp(λ1),...,Xn~Exp(λn) independent:\n"
            "  M = min Xi ~ Exp(λ1+...+λn)\n"
            "  P(Xi = M) = λi / (Σ λj)\n"
            "  M is INDEPENDENT of the rank ordering Π=(i1,...,in)")

    subheading("Poisson Process (rate λ)")
    formula("  Counting process {N(t)} with:\n"
            "  1. Independent increments\n"
            "  2. P(N(t+h)-N(t)=1) = λh + o(h);  P(≥2 events) = o(h)\n"
            "  => N(t) ~ Poisson(λt)  [E=λt, Var=λt]\n"
            "  => Interarrival times T1,T2,... i.i.d. ~ Exp(λ)")
    body("Two views: (counting) N(t)~Poisson(λt) with indep. increments; "
         "(waiting-time) interarrivals i.i.d. Exp(λ). Use whichever is easier.")

    subheading("Splitting and Superposition")
    formula("  Thinning: label each event type I w.p. p, type II w.p. 1-p\n"
            "    => N1~PP(λp), N2~PP(λ(1-p)), independent\n"
            "  Superposition: N(1)+N(2) ~ PP(λ1+λ2)\n"
            "  Bernoulli labeling: given N(t)=n, N1(t)|N(t)=n ~ Binom(n,p), p=λ1/(λ1+λ2)\n"
            "  Order stats: given N(t)=n, arrivals (S1,...,Sn) ~ order stats of n i.i.d. Unif(0,t)")

    subheading("Nonhomogeneous Poisson Process")
    formula("  Rate λ(t) (time-varying). m(t) = ∫_0^t λ(s)ds  (mean value function)\n"
            "  N(t) ~ Poisson(m(t)).  Increments INDEPENDENT but NOT stationary.")

    subheading("Compound Poisson Process")
    formula("  S(t) = Σ_{i=1}^{N(t)} Xi,  Xi i.i.d., indep of N(t)~PP(λ)\n"
            "  E[S(t)] = λt E[X1]\n"
            "  Var(S(t)) = λt E[X1²]  (= λt·E[X²], not λt·Var(X)!)\n"
            "  CLT: S(t) ≈ N(λt E[Y], λt E[Y²])  for large t")
    pdf.ln(3)

    # ── Ch 6
    heading("CHAPTER 6: Continuous-Time Markov Chains (CTMCs)")
    subheading("Definition")
    body("CTMC {X(t),t≥0}: Markov property in continuous time. "
         "Key consequence of time-homogeneity + Markov property: "
         "holding time in state i must be memoryless → Ti ~ Exp(vi). "
         "So the chain is defined by: (i) rates vi (sojourn rates), (ii) jump matrix Pij.")

    subheading("Instantaneous Transition Rates")
    formula("  qij = vi · Pij  (i≠j),  vi = Σ_{j≠i} qij\n"
            "  Small-time: P(leave i in (t,t+h]) ≈ vi·h\n"
            "              P(go i→j in (t,t+h]) ≈ qij·h")

    subheading("Birth–Death Processes")
    formula("  Rates: λn (birth n→n+1), μn (death n→n-1), μ0=0\n"
            "  vn = λn+μn,  Pn,n+1 = λn/(λn+μn)\n"
            "  M/M/1: λn=λ (all n), μn=μ (n≥1)\n"
            "  M/M/s: λn=λ (all n), μn=nμ (1≤n≤s), sμ (n>s)")

    subheading("Kolmogorov Equations")
    formula("  Backward: P'ij(t) = -vi Pij(t) + Σ_{k≠i} qik Pkj(t)\n"
            "  Forward:  P'ij(t) = -vj Pij(t) + Σ_{k≠j} qkj Pik(t)\n"
            "  Matrix form: P'(t) = R·P(t) = P(t)·R  where R_ij = qij (i≠j), R_ii = -vi\n"
            "  Solution: P(t) = e^(Rt) = Σ_{n=0}^∞ (Rt)^n/n!")

    subheading("Limiting Probabilities & Balance Equations")
    formula("  Global balance: vj Pj = Σ_{k≠j} Pk qkj  (rate out = rate in)\n"
            "  Birth-death local balance: λn Pn = μ_{n+1} P_{n+1}\n"
            "  => Pn = (λ0...λ_{n-1})/(μ1...μn) · P0\n"
            "  P0 = [1 + Σ_{n=1}^∞ (λ0...λ_{n-1})/(μ1...μn)]^(-1)\n"
            "  M/M/1: Pn = (1-ρ)ρ^n,  ρ=λ/μ<1")

    subheading("Time Reversibility (CTMC)")
    formula("  Reversed chain rates: qij reversed = Pj qji / Pi\n"
            "  Time reversible iff DETAILED BALANCE: Pi qij = Pj qji  for all i≠j\n"
            "  Every ergodic birth-death process is time reversible.\n"
            "  Truncation: if time-reversible chain truncated to A (irreducible on A),\n"
            "    then P^A_j = Pj / (Σ_{i∈A} Pi)  for j∈A")

    pdf.ln(4)
    body("─" * 80)
    body("END OF STUDY NOTES — ISE 5414 Random Processes (Chapters 1–6)")

    buf = BytesIO()
    buf.write(pdf.output())
    buf.seek(0)
    return buf


# ─────────────────────────────────────────────────────────────────────────────
# ====================== CHAPTER PAGES ========================================
# ─────────────────────────────────────────────────────────────────────────────


# ─────────────────────────────────────────────────────────────────────────────
# CHAPTERS  — textbook-quality prose, worked examples, and interactive labs
# ─────────────────────────────────────────────────────────────────────────────

def chapter1():
    ch_header("Chapter 1", "Probability Theory",
              "The mathematical foundation of uncertainty — events, axioms, and conditional reasoning")

    tabs = st.tabs(["§1–2  Events & Axioms", "§3–4  Conditional Probability",
                    "§5  Independence & Bayes", "§6  Continuity", "🔬 Lab"])

    # ── §1–2 ─────────────────────────────────────────────────────────────────
    with tabs[0]:
        sec("Sample Spaces and Events")
        prose("Before we can assign numbers to chances, we need a precise vocabulary for "
              "describing outcomes and collections of outcomes. An <b>experiment</b> is any "
              "procedure whose result cannot be determined in advance — flipping a coin, "
              "measuring how long until a machine fails, or observing the number of customers "
              "arriving in an hour. All conceivable outcomes live together in the "
              "<b>sample space S</b>, and any subset of S that we care to study is called "
              "an <b>event</b>.")
        prose("The set-theoretic language of events is not just notation — it is the grammar "
              "through which all of probability is expressed. Every question about chance "
              "is a question about whether a certain subset of S was realized.")

        definition("Sample Space, Outcome, and Event",
            "An <b>experiment</b> produces a single outcome ω from a set S called the "
            "<b>sample space</b>. An <b>event</b> E is any subset E ⊆ S. We say "
            "E <em>occurs</em> when the realized outcome ω lies in E.")

        prose("Events are sets, so they obey all of set algebra. The three fundamental "
              "operations are complementation, union, and intersection:")
        st.latex(r"E^c = S \setminus E \qquad E \cup F \qquad E \cap F")
        prose("Two events are <b>mutually exclusive</b> (disjoint) when E ∩ F = ∅ — "
              "they cannot both occur. The empty set ∅ is the impossible event.")

        proposition("De Morgan's Laws",
            "These identities convert between union and intersection of complements:"
            "<ul><li>(E ∪ F)<sup>c</sup> = E<sup>c</sup> ∩ F<sup>c</sup></li>"
            "<li>(E ∩ F)<sup>c</sup> = E<sup>c</sup> ∪ F<sup>c</sup></li></ul>"
            "In plain language: <em>\"not (A or B)\" = \"(not A) and (not B).\"</em>  "
            "Memorize these — they appear constantly when computing complements of complex events "
            "in stochastic processes.")

        keyidea("In random processes, the events we study are built from primitives: "
                "{X<sub>t</sub> ∈ A}, {τ ≤ t}, {sup<sub>s≤t</sub> X<sub>s</sub> ≥ a}. "
                "Every one of them is a union, intersection, or complement of simpler sets. "
                "Event algebra is the grammar of the entire course.")

        divider()
        sec("The Probability Axioms")
        prose("A probability measure assigns a number to each event, quantifying how likely "
              "that event is to occur. Not every assignment qualifies — the numbers must satisfy "
              "three axioms that encode our intuitions about chance.")

        definition("Probability Measure",
            "A function P(·) is a <b>probability</b> if it satisfies three axioms:<br><br>"
            "(i) <b>Non-negativity:</b> 0 ≤ P(E) ≤ 1 for all events E.<br>"
            "(ii) <b>Normalization:</b> P(S) = 1. Something must happen.<br>"
            "(iii) <b>Countable additivity:</b> If E₁, E₂, … are pairwise disjoint, then "
            "P(E₁ ∪ E₂ ∪ ···) = P(E₁) + P(E₂) + ···")

        prose("These three axioms are the entire foundation of probability theory. Everything "
              "else we will ever use — including the Central Limit Theorem, the theory of "
              "Markov chains, and Itô's formula — is derived from them. Let us see "
              "what follows immediately.")

        proposition("Basic Consequences",
            "<ul>"
            "<li>P(E<sup>c</sup>) = 1 − P(E)&ensp;<em>(complement rule)</em></li>"
            "<li>P(∅) = 0&ensp;<em>(the impossible event has probability zero)</em></li>"
            "<li>E ⊆ F ⟹ P(E) ≤ P(F)&ensp;<em>(monotonicity)</em></li>"
            "<li>P(E ∪ F) = P(E) + P(F) − P(E ∩ F)&ensp;<em>(inclusion-exclusion for two events)</em></li>"
            "</ul>")

        prose("The last identity is proved by writing E ∪ F as the disjoint union "
              "E ∪ (F ∩ E<sup>c</sup>), and writing F = (E ∩ F) ∪ (F ∩ E<sup>c</sup>). "
              "Applying additivity to both, then subtracting, gives the formula. "
              "The general version handles arbitrarily many events.")

        proposition("Inclusion–Exclusion (General Form)",
            "P(E₁ ∪ ··· ∪ Eₙ) = ∑P(Eᵢ) − ∑P(Eᵢ∩Eⱼ) + ∑P(Eᵢ∩Eⱼ∩Eₖ) − ···<br><br>"
            "The alternating signs correct for the over-counting that a naive sum would produce. "
            "When all events are disjoint the formula collapses to plain additivity.")

        proposition("Union Bound (Boole's Inequality)",
            "For any events E₁, …, Eₙ: P(E₁ ∪ ··· ∪ Eₙ) ≤ P(E₁) + ··· + P(Eₙ).<br><br>"
            "This is a coarse upper bound that ignores overlaps, but it is universal "
            "and sufficient for bounding the probability of rare events in many applications.")

        warning("Assuming equal-likelihood without explicit justification is one of the most "
                "common errors in probability. The formula P(E) = |E|/|S| applies <b>only</b> "
                "when all outcomes are genuinely equally likely by symmetry.")

    # ── §3–4 ─────────────────────────────────────────────────────────────────
    with tabs[1]:
        sec("Conditional Probability")
        prose("Probability measures uncertainty about an experiment's outcome. When we "
              "acquire <em>partial information</em> — we learn that some event F occurred — "
              "our uncertainty changes and our probability assignments must update. "
              "Conditional probability formalizes this update.")
        prose("Intuitively, conditioning on F restricts the universe from S to F. "
              "Within this restricted universe, the chance of E is the proportion of F "
              "that is also in E. Dividing by P(F) rescales so the restricted probability "
              "still integrates to 1.")

        definition("Conditional Probability",
            "If P(F) > 0, the <b>conditional probability of E given F</b> is:<br><br>"
            "P(E | F) = P(E ∩ F) / P(F)<br><br>"
            "The requirement P(F) > 0 is essential — conditioning on an impossible event "
            "is undefined. When P(F) = 0, we either say the conditional probability "
            "is undefined, or handle it with more advanced measure-theoretic tools.")

        prose("Rearranging gives the multiplication rule, which is surprisingly powerful:")

        proposition("Multiplication Rule and Chain Rule",
            "<b>Multiplication Rule:</b><br>"
            "P(E ∩ F) = P(E | F) · P(F) = P(F | E) · P(E)<br><br>"
            "<b>Chain Rule (n events):</b><br>"
            "P(E₁ ∩ E₂ ∩ ··· ∩ Eₙ) = P(E₁) · P(E₂|E₁) · P(E₃|E₁∩E₂) ··· P(Eₙ|E₁∩···∩Eₙ₋₁)<br><br>"
            "The chain rule is how we compute the probability of a <em>sequence</em> of events, "
            "each conditioned on everything that came before. It is the probabilistic law "
            "underlying the definition of Markov chains.")

        divider()
        sec("The Law of Total Probability")
        prose("Often the direct computation of P(E) is hard, but P(E | Bᵢ) is easy for "
              "each element of a partition. The law of total probability lets us assemble "
              "these conditional probabilities into P(E) by a weighted average.")

        definition("Partition",
            "Events B₁, …, Bₘ form a <b>partition</b> of S when they are:<br>"
            "(i) Mutually exclusive: Bᵢ ∩ Bⱼ = ∅ for i ≠ j,<br>"
            "(ii) Exhaustive: B₁ ∪ ··· ∪ Bₘ = S,<br>"
            "(iii) All positive probability: P(Bᵢ) > 0 for each i.<br><br>"
            "A partition is a set of scenarios: exactly one scenario must be true.")

        theorem("Law of Total Probability",
            "If B₁, …, Bₘ partition S, then for any event E:<br><br>"
            "P(E) = ∑ᵢ P(E | Bᵢ) · P(Bᵢ)<br><br>"
            "<b>Strategy:</b> identify a partition so that P(E | Bᵢ) is easy in each case, "
            "compute those conditional probabilities, then average them weighted by P(Bᵢ).")

        example("Two Machine Types",
            "A factory produces components on Machine A (60% of output) and Machine B (40%). "
            "Defect rates: P(defect|A) = 0.02, P(defect|B) = 0.05.<br><br>"
            "P(defect) = P(defect|A)·P(A) + P(defect|B)·P(B)<br>"
            "= (0.02)(0.60) + (0.05)(0.40) = 0.012 + 0.020 = <b>0.032</b>.<br><br>"
            "3.2% of all components are defective.")

    # ── §5 ───────────────────────────────────────────────────────────────────
    with tabs[2]:
        sec("Independence of Events")
        prose("Two events are <b>independent</b> when knowledge that one occurred gives "
              "no information about whether the other occurred. This is a symmetrical "
              "relationship: if E tells us nothing about F, then F tells us nothing about E.")

        definition("Independence",
            "Events E and F are <b>independent</b> if P(E ∩ F) = P(E) · P(F).<br><br>"
            "Equivalently (when P(F) > 0): P(E | F) = P(E). Learning F leaves P(E) unchanged.<br><br>"
            "A collection {E₁, …, Eₙ} is <b>mutually independent</b> if for every "
            "subset I ⊆ {1, …, n}: P(∩ᵢ∈I Eᵢ) = ∏ᵢ∈I P(Eᵢ).")

        warning("Pairwise independence does <b>NOT</b> imply mutual independence. "
                "This gap matters in stochastic processes: if n component lifetimes are "
                "only pairwise independent, we cannot factor their joint distribution, "
                "and much of the theory breaks down.")

        divider()
        sec("Bayes' Theorem")
        prose("Bayes' theorem is the engine of probabilistic inference. Given a partition "
              "of possible causes B₁, …, Bₘ and an observed effect E, it tells us "
              "how to compute the probability of each cause given the effect. "
              "This is the foundation of Bayesian statistics, machine learning, and diagnosis systems.")

        theorem("Bayes' Theorem",
            "If B₁, …, Bₘ partition S and P(E) > 0, then for any j:<br><br>"
            "P(Bⱼ | E) = P(E | Bⱼ) · P(Bⱼ) / ∑ᵢ P(E | Bᵢ) · P(Bᵢ)<br><br>"
            "The denominator is simply P(E) by the law of total probability. "
            "The terms have names: <b>prior</b> P(Bⱼ), <b>likelihood</b> P(E|Bⱼ), "
            "<b>posterior</b> P(Bⱼ|E).")

        prose("The formula says: to update your belief about Bⱼ in light of evidence E, "
              "multiply the prior probability P(Bⱼ) by how consistent E is with Bⱼ "
              "(the likelihood), then normalize so all posteriors sum to 1.")

        example("Medical Screening Test",
            "A disease affects 1% of the population. A test has sensitivity P(+|D) = 99% "
            "and specificity P(−|Healthy) = 95% (so P(+|Healthy) = 5%). "
            "A random person tests positive. What is P(disease | +)?<br><br>"
            "P(+) = (0.99)(0.01) + (0.05)(0.99) = 0.0099 + 0.0495 = 0.0594<br>"
            "P(D|+) = (0.99 × 0.01) / 0.0594 ≈ <b>16.7%</b><br><br>"
            "Despite a 99%-sensitive test, most positive results are false positives! "
            "The low 1% prevalence swamps the accuracy. This is the <b>base-rate fallacy</b>: "
            "ignoring the prior is one of the most common errors in medical and legal reasoning.")

        keyidea("The denominator P(E) = ∑P(E|Bᵢ)P(Bᵢ) is a normalization constant. "
                "The heart of Bayes is the numerator: posterior ∝ likelihood × prior.")

    # ── §6 ───────────────────────────────────────────────────────────────────
    with tabs[3]:
        sec("Continuity of Probability")
        prose("The third axiom — countable additivity — has a powerful and perhaps surprising "
              "consequence: probability is continuous with respect to monotone limits of events. "
              "This means we can pass limits through the probability sign, provided the events "
              "are increasing or decreasing.")

        theorem("Continuity from Below",
            "If E₁ ⊆ E₂ ⊆ E₃ ⊆ ··· is an increasing sequence of events, then:<br><br>"
            "P(∪ₙ Eₙ) = lim<sub>n→∞</sub> P(Eₙ)")

        theorem("Continuity from Above",
            "If E₁ ⊇ E₂ ⊇ E₃ ⊇ ··· is a decreasing sequence of events, then:<br><br>"
            "P(∩ₙ Eₙ) = lim<sub>n→∞</sub> P(Eₙ)")

        subsec("Proof of Continuity from Below")
        prose("The proof is a model of elegant mathematical reasoning. Define the disjoint "
              "increments: F₁ = E₁ and Fₙ = Eₙ \\ Eₙ₋₁ for n ≥ 2. "
              "These are pairwise disjoint by construction. Notice that "
              "Eₙ = F₁ ∪ ··· ∪ Fₙ and ∪Eₙ = ∪Fₖ. Now apply countable additivity:")
        st.latex(r"P\!\left(\bigcup_{n=1}^\infty E_n\right) = \sum_{k=1}^\infty P(F_k) = \lim_{n\to\infty}\sum_{k=1}^n P(F_k) = \lim_{n\to\infty} P(E_n). \quad \square")

        remark("These continuity results are used in random processes when we write events like "
               "{τ ≤ t} = ∪ₙ{τ ≤ t − 1/n} and need to take limits inside probabilities. "
               "They justify many seemingly obvious manipulations that actually require proof.")

        example("The Derangement Probability Converges to 1/e",
            "Place n letters in n envelopes uniformly at random. "
            "Let Aₙ = 'no letter goes in its correct envelope' (a <em>derangement</em>). "
            "By inclusion-exclusion: P(Aₙ) = ∑ₖ₌₀ⁿ (−1)ᵏ/k!. "
            "This converges to e⁻¹ ≈ 0.3679 as n → ∞, and it does so extremely fast: "
            "for n ≥ 6, P(Aₙ) ≈ 1/e to six decimal places. "
            "Whether 10 or 10 million letters are shuffled, the chance that none is correct "
            "is essentially the same universal constant.")

    # ── Lab ───────────────────────────────────────────────────────────────────
    with tabs[4]:
        lab_header("Bayes' Theorem Calculator")
        col1, col2 = st.columns([1, 1])
        with col1:
            prior = st.slider("Prior P(Disease) — prevalence", 0.001, 0.40, 0.01, 0.001, format="%.3f")
            sens  = st.slider("Sensitivity P(+ | Disease)", 0.50, 1.00, 0.99, 0.01)
            spec  = st.slider("Specificity P(− | Healthy)", 0.50, 1.00, 0.95, 0.01)
            tp = sens * prior
            fp = (1-spec) * (1-prior)
            ppv = tp / (tp + fp)
            npv = (spec*(1-prior)) / (spec*(1-prior) + (1-sens)*prior)
            st.metric("P(Disease | positive test) — PPV", f"{ppv:.2%}")
            st.metric("P(Healthy | negative test) — NPV", f"{npv:.3%}")
            st.metric("Overall P(positive test)", f"{tp+fp:.3%}")
        with col2:
            prange = np.linspace(0.001, 0.40, 300)
            ppv_c = (sens*prange) / (sens*prange + (1-spec)*(1-prange))
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=prange, y=ppv_c, fill='tozeroy',
                line=dict(color=PCOL[0], width=2.5), name="PPV"))
            fig.add_vline(x=prior, line_dash="dot", line_color=PCOL[1],
                annotation_text=f"current prior={prior:.3f}", annotation_font_size=10)
            fig.update_layout(title="PPV vs prevalence (prior)",
                xaxis_title="Prior P(Disease)", yaxis_title="P(Disease | positive test)",
                **PL, height=310)
            st.plotly_chart(fig, use_container_width=True)
        keyidea(f"With sensitivity={sens:.0%} and specificity={spec:.0%}, a positive test "
                f"only means disease {ppv:.1%} of the time when prevalence is {prior:.1%}. "
                "The low prior completely dominates. Move the prevalence slider to see how dramatically PPV changes.")

        divider()
        lab_header("Derangements — Convergence to 1/e")
        ns = list(range(1, 26))
        ps = [sum((-1)**k/math.factorial(k) for k in range(n+1)) for n in ns]
        fig2 = go.Figure()
        fig2.add_trace(go.Scatter(x=ns, y=ps, mode='lines+markers',
            line=dict(color=PCOL[0], width=2), marker=dict(size=7), name="P(derangement)"))
        fig2.add_hline(y=1/math.e, line_dash="dash", line_color=PCOL[1],
            annotation_text=f"1/e ≈ {1/math.e:.5f}")
        fig2.update_layout(title="P(no letter in correct envelope) → 1/e",
            xaxis_title="n", yaxis_title="Probability", **PL, height=310)
        st.plotly_chart(fig2, use_container_width=True)


def chapter2():
    ch_header("Chapter 2", "Random Variables",
              "Turning outcomes into numbers — distributions, expectation, and the limit theorems")

    tabs = st.tabs(["§1  RVs & CDFs", "§2  Discrete Distributions", "§3  Continuous Distributions",
                    "§4  Expectation & Variance", "§5  MGFs & Transforms",
                    "§6  Inequalities & Limit Theorems", "🔬 Lab"])

    # ── §1 ────────────────────────────────────────────────────────────────────
    with tabs[0]:
        sec("From Events to Numbers")
        prose("The event-level framework is conceptually clean, but most practical quantities "
              "are numerical: how many defective items, how long until failure, what is "
              "the stock price. A <b>random variable</b> bridges this gap — it is a "
              "function that maps every outcome ω to a number X(ω), converting an abstract "
              "experiment into a quantity we can measure, average, and analyze.")
        prose("The notation P(X ∈ A) means P({ω : X(ω) ∈ A}) — the probability that the "
              "outcome falls in the set {ω : X(ω) ∈ A}. This is standard shorthand and we "
              "will use it throughout without further comment.")

        definition("Random Variable",
            "A <b>random variable</b> X is a function X : S → ℝ that assigns a real number "
            "to each outcome ω ∈ S. The <b>distribution</b> of X is the collection of all "
            "probabilities P(X ∈ A) for measurable sets A ⊆ ℝ.")

        keyidea("A stochastic process {X(t)}ₜ≥₀ is simply a collection of random variables "
                "indexed by time. For each fixed t, X(t) is an ordinary random variable. "
                "Mastering single random variables is the necessary foundation for processes.")

        prose("The most complete single-number description of a random variable's distribution "
              "is its cumulative distribution function.")

        definition("Cumulative Distribution Function (CDF)",
            "The <b>CDF</b> of X is F(b) = P(X ≤ b), defined for all b ∈ ℝ. "
            "It completely determines the distribution of X. Properties:<br>"
            "<ul><li>F is nondecreasing: a ≤ b ⟹ F(a) ≤ F(b)</li>"
            "<li>Limits: lim<sub>b→−∞</sub>F(b) = 0 and lim<sub>b→+∞</sub>F(b) = 1</li>"
            "<li>Right-continuous: F(b) = lim<sub>ε↓0</sub>F(b+ε)</li>"
            "<li>Interval probability: P(a &lt; X ≤ b) = F(b) − F(a)</li></ul>")

        remark("For a <b>continuous</b> random variable, P(X = a) = 0 for every point a. "
               "Probability lives on intervals, not points. So P(a &lt; X &lt; b) = P(a ≤ X ≤ b). "
               "This is why we can be casual about strict vs non-strict inequalities for continuous RVs.")

    # ── §2 ────────────────────────────────────────────────────────────────────
    with tabs[1]:
        sec("Discrete Distributions — The Key Families")
        prose("A random variable is <b>discrete</b> if it takes values in a countable set. "
              "Its distribution is completely described by its probability mass function (PMF). "
              "The four families below appear in virtually every applied probability model.")

        definition("PMF",
            "The <b>probability mass function</b> of a discrete RV X is p(a) = P(X = a). "
            "It satisfies p(a) ≥ 0 and ∑ₐ p(a) = 1. "
            "The CDF is F(b) = ∑_{a≤b} p(a).")

        chosen = st.selectbox("Select a distribution to study in depth",
            ["Bernoulli(p)", "Binomial(n, p)", "Geometric(p)", "Poisson(λ)"])

        if chosen == "Bernoulli(p)":
            p = st.slider("p (success probability)", 0.01, 0.99, 0.40, 0.01)
            prose(f"The Bernoulli distribution is the atom of discrete probability. "
                  f"It models a single trial with two outcomes: success (1) with probability "
                  f"p = {p:.2f} and failure (0) with probability 1 − p = {1-p:.2f}. "
                  f"Every more complex model — Binomial, Geometric, Negative Binomial — "
                  f"is built from Bernoulli trials.")
            definition("Bernoulli(p)",
                f"P(X = 1) = p = {p:.2f},  P(X = 0) = 1 − p = {1-p:.2f}.<br>"
                f"E[X] = p = {p:.2f}.  Var(X) = p(1−p) = {p*(1-p):.4f}.  "
                f"MGF: M(t) = (1−p) + pe<sup>t</sup>.")
            fig = go.Figure(go.Bar(x=["X = 0", "X = 1"], y=[1-p, p],
                marker_color=[PCOL[1], PCOL[0]]))
            fig.update_layout(title="PMF of Bernoulli(p)", **PL, height=260)
            st.plotly_chart(fig, use_container_width=True)

        elif chosen == "Binomial(n, p)":
            n = st.slider("n (number of trials)", 1, 60, 20)
            p = st.slider("p (success probability)", 0.01, 0.99, 0.40, 0.01)
            xs = np.arange(0, n+1)
            pmf = sps.binom.pmf(xs, n, p)
            cdf_v = sps.binom.cdf(xs, n, p)
            prose(f"The Binomial(n, p) distribution counts the number of successes in "
                  f"{n} independent Bernoulli(p) trials. It is the workhorse of discrete probability. "
                  f"The key insight is: X = X₁ + ··· + X_n where each Xᵢ ~ Bernoulli(p) independently. "
                  f"This decomposition makes computing E[X] and Var(X) trivial via linearity.")
            definition("Binomial(n, p)",
                f"P(X = k) = C(n,k) · p<sup>k</sup>(1−p)<sup>n−k</sup> for k = 0, 1, …, n.<br>"
                f"E[X] = np = {n*p:.2f}.  Var(X) = np(1−p) = {n*p*(1-p):.2f}.<br>"
                f"MGF: M(t) = ((1−p) + pe<sup>t</sup>)<sup>n</sup>.")
            remark("Since X is a sum of n i.i.d. Bernoulli(p) variables, E[X] = n·p follows "
                   "immediately from linearity of expectation — no calculation needed. "
                   "Similarly Var(X) = n·Var(X₁) = np(1−p) by independence.")
            fig = make_subplots(1, 2, subplot_titles=["PMF", "CDF"])
            fig.add_trace(go.Bar(x=xs, y=pmf, marker_color=PCOL[0], name="PMF"), 1, 1)
            fig.add_trace(go.Scatter(x=xs, y=cdf_v, mode='lines+markers',
                line=dict(color=PCOL[1], shape='hv'), name="CDF"), 1, 2)
            fig.update_layout(**PL, height=300, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        elif chosen == "Geometric(p)":
            p = st.slider("p (success probability)", 0.05, 0.95, 0.30, 0.05)
            xs = np.arange(1, 31)
            pmf = sps.geom.pmf(xs, p)
            cdf_v = sps.geom.cdf(xs, p)
            prose(f"The Geometric(p) distribution models the waiting time until the first "
                  f"success in a sequence of independent Bernoulli(p) trials. "
                  f"With p = {p:.2f}, the expected wait is 1/p = {1/p:.1f} trials. "
                  f"Its defining property — the memoryless property — makes it the discrete "
                  f"analog of the exponential distribution, which we will study extensively in Chapter 5.")
            definition("Geometric(p)",
                f"P(X = n) = (1−p)<sup>n−1</sup>p for n = 1, 2, 3, …<br>"
                f"E[X] = 1/p = {1/p:.2f}.  Var(X) = (1−p)/p² = {(1-p)/p**2:.2f}.<br>"
                f"MGF: M(t) = pe<sup>t</sup> / (1 − (1−p)e<sup>t</sup>) for t &lt; −ln(1−p).")
            proposition("Memoryless Property",
                "P(X > m+n | X > m) = P(X > n) for all m, n ≥ 0.<br><br>"
                "If you've waited m trials with no success, the remaining wait looks the same "
                "as if you just started. The Geometric is the <b>unique discrete</b> memoryless "
                "distribution. Its continuous counterpart is Exp(λ) (Chapter 5).")
            fig = make_subplots(1, 2, subplot_titles=["PMF", "CDF"])
            fig.add_trace(go.Bar(x=xs, y=pmf, marker_color=PCOL[0]), 1, 1)
            fig.add_trace(go.Scatter(x=xs, y=cdf_v, mode='lines+markers',
                line=dict(color=PCOL[1], shape='hv')), 1, 2)
            fig.update_layout(**PL, height=300, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        else:  # Poisson
            lam = st.slider("λ (rate parameter)", 0.5, 20.0, 5.0, 0.5)
            xs = np.arange(0, max(30, int(lam*3)+1))
            pmf = sps.poisson.pmf(xs, lam)
            cdf_v = sps.poisson.cdf(xs, lam)
            prose(f"The Poisson(λ) distribution models counts of rare, independent events in "
                  f"a fixed interval of time or space — calls to a call center, defects on a "
                  f"chip, particles emitted by a radioactive source. "
                  f"Its most distinctive feature is that mean = variance = λ = {lam}. "
                  f"In practice, if your data has variance much larger than the mean, "
                  f"the Poisson model is inappropriate (consider negative Binomial or mixed Poisson).")
            definition("Poisson(λ)",
                f"P(X = k) = e<sup>−λ</sup>λ<sup>k</sup>/k! for k = 0, 1, 2, …<br>"
                f"E[X] = Var(X) = λ = {lam}.<br>"
                f"MGF: M(t) = exp(λ(e<sup>t</sup> − 1)). A hallmark: <b>mean = variance</b>.")
            proposition("Poisson Approximation to Binomial",
                "If X ~ Binomial(n, p) with n large, p small, and λ = np moderate, then "
                "P(X = k) ≈ e<sup>−λ</sup>λ<sup>k</sup>/k!. "
                "Le Cam's theorem bounds the total variation error by 2λp = 2np².")
            fig = make_subplots(1, 2, subplot_titles=["PMF", "CDF"])
            fig.add_trace(go.Bar(x=xs, y=pmf, marker_color=PCOL[0]), 1, 1)
            fig.add_trace(go.Scatter(x=xs, y=cdf_v, mode='lines+markers',
                line=dict(color=PCOL[1], shape='hv')), 1, 2)
            fig.update_layout(**PL, height=300, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("---")
        st.markdown("**Quick Comparison: All Discrete Distributions**")
        df = pd.DataFrame({
            "Distribution": ["Bernoulli(p)", "Binomial(n,p)", "Geometric(p)", "Poisson(λ)"],
            "PMF p(k)": ["p^k(1−p)^(1−k), k∈{0,1}", "C(n,k)p^k(1−p)^(n−k)", "(1−p)^(k−1)p", "e^(−λ)λ^k/k!"],
            "Mean": ["p", "np", "1/p", "λ"],
            "Variance": ["p(1−p)", "np(1−p)", "(1−p)/p²", "λ"],
            "MGF": ["1−p+pe^t", "(1−p+pe^t)^n", "pe^t/(1−(1−p)e^t)", "exp{λ(e^t−1)}"]
        })
        st.dataframe(df, use_container_width=True, hide_index=True)

    # ── §3 ────────────────────────────────────────────────────────────────────
    with tabs[2]:
        sec("Continuous Distributions — The Key Families")
        prose("A <b>continuous</b> random variable takes values in an uncountable set "
              "(typically an interval or all of ℝ). Since individual points have probability "
              "zero, we describe the distribution through a <b>probability density function</b>.")

        definition("PDF and the Continuous CDF",
            "X is <b>continuous</b> with density f if P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx for all a &lt; b.<br>"
            "The density satisfies f(x) ≥ 0 and ∫₋∞^∞ f(x) dx = 1.<br>"
            "CDF: F(a) = ∫₋∞ᵃ f(x) dx.  Fundamental theorem: f(x) = F'(x) wherever F is differentiable.")

        d2 = st.selectbox("Explore a continuous distribution",
            ["Exponential(λ)", "Normal(μ, σ²)", "Gamma(α, λ)", "Uniform(a, b)"])

        if d2 == "Exponential(λ)":
            lam = st.slider("λ (rate)", 0.10, 5.0, 1.0, 0.10)
            xs = np.linspace(0, 6/lam, 400)
            prose(f"The Exponential distribution with rate λ = {lam:.2f} is the "
                  f"continuous-time version of the Geometric. It models waiting times "
                  f"under a <em>constant hazard rate</em>: the probability of an event "
                  f"in the next small interval [t, t+h] is approximately λh, regardless "
                  f"of how much time has already elapsed. This memoryless property makes "
                  f"it the foundation of the entire Poisson process theory in Chapter 5.")
            definition("Exponential(λ)",
                f"f(x) = λe<sup>−λx</sup>, x ≥ 0.  CDF: F(x) = 1 − e<sup>−λx</sup>.<br>"
                f"E[X] = 1/λ = {1/lam:.3f}.  Var(X) = 1/λ² = {1/lam**2:.4f}.<br>"
                f"MGF: M(t) = λ/(λ − t) for t &lt; λ.  CV = 1 (std dev = mean).")
            proposition("Memoryless Property",
                "P(X > s+t | X > s) = P(X > t) for all s, t ≥ 0.<br><br>"
                "Proof: P(X>s+t)/P(X>s) = e<sup>−λ(s+t)</sup>/e<sup>−λs</sup> = e<sup>−λt</sup> = P(X>t). ✓<br><br>"
                "The Exponential is the <b>unique continuous</b> memoryless distribution.")
            pdf = sps.expon.pdf(xs, scale=1/lam)
            cdf_v = sps.expon.cdf(xs, scale=1/lam)
        elif d2 == "Normal(μ, σ²)":
            mu  = st.slider("μ (mean)", -5.0, 5.0, 0.0, 0.5)
            sig = st.slider("σ (std dev)", 0.1, 4.0, 1.0, 0.1)
            xs = np.linspace(mu - 4*sig, mu + 4*sig, 400)
            prose(f"The Normal distribution is the most important distribution in all of "
                  f"statistics, by virtue of the Central Limit Theorem: sums of many "
                  f"independent random variables are approximately Normal regardless of "
                  f"the shape of the underlying distribution. It is bell-shaped, symmetric "
                  f"about μ = {mu:.1f}, with 68% of probability within one σ of the mean, "
                  f"95% within two σ, and 99.7% within three σ.")
            definition("Normal(μ, σ²)",
                f"f(x) = exp(−(x−μ)²/2σ²) / (σ√(2π))  for x ∈ ℝ.<br>"
                f"E[X] = μ = {mu:.1f}.  Var(X) = σ² = {sig**2:.2f}.  "
                f"MGF: M(t) = exp(μt + σ²t²/2).<br>"
                f"Key: aX + b ~ N(aμ+b, a²σ²) for any constants a, b.")
            pdf = sps.norm.pdf(xs, mu, sig)
            cdf_v = sps.norm.cdf(xs, mu, sig)
        elif d2 == "Gamma(α, λ)":
            alpha = st.slider("α (shape)", 0.5, 10.0, 2.0, 0.5)
            lam   = st.slider("λ (rate)", 0.1, 5.0, 1.0, 0.1)
            xs = np.linspace(0, (alpha + 4*alpha**0.5)/lam, 400)
            prose(f"The Gamma distribution generalizes the Exponential. When α is a "
                  f"positive integer, Gamma(α, λ) equals the sum of α independent "
                  f"Exp(λ) random variables — it is the waiting time until the α-th "
                  f"event in a Poisson process. The shape parameter α controls "
                  f"how 'peaked' vs 'spread out' the distribution is.")
            definition("Gamma(α, λ)",
                f"f(x) = λe<sup>−λx</sup>(λx)<sup>α−1</sup>/Γ(α), x ≥ 0.<br>"
                f"E[X] = α/λ = {alpha/lam:.2f}.  Var(X) = α/λ² = {alpha/lam**2:.3f}.<br>"
                f"When α ∈ ℤ⁺: sum of α i.i.d. Exp(λ) variables.")
            pdf = sps.gamma.pdf(xs, alpha, scale=1/lam)
            cdf_v = sps.gamma.cdf(xs, alpha, scale=1/lam)
        else:
            a = st.slider("a (lower)", -5.0, 4.0, 0.0, 0.5)
            b = st.slider("b (upper)", a+0.1, 10.0, 1.0, 0.5)
            xs = np.linspace(a-0.5, b+0.5, 400)
            prose(f"The Uniform(a, b) distribution assigns equal probability density to "
                  f"every point in [a, b]. It represents complete ignorance within a known range. "
                  f"Its CDF is a straight line on [a, b], rising from 0 to 1 uniformly.")
            definition("Uniform(a, b)",
                f"f(x) = 1/(b−a) for a &lt; x &lt; b, else 0.<br>"
                f"E[X] = (a+b)/2 = {(a+b)/2:.2f}.  Var(X) = (b−a)²/12 = {(b-a)**2/12:.3f}.")
            pdf = sps.uniform.pdf(xs, a, b-a)
            cdf_v = sps.uniform.cdf(xs, a, b-a)

        fig = make_subplots(1, 2, subplot_titles=["Density f(x)", "CDF F(x)"])
        fig.add_trace(go.Scatter(x=xs, y=pdf, fill='tozeroy',
            line=dict(color=PCOL[0], width=2)), 1, 1)
        fig.add_trace(go.Scatter(x=xs, y=cdf_v,
            line=dict(color=PCOL[1], width=2)), 1, 2)
        fig.update_layout(**PL, height=300, showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    # ── §4 ────────────────────────────────────────────────────────────────────
    with tabs[3]:
        sec("Expectation — The Center of Mass of a Distribution")
        prose("The expectation (mean) of a random variable is its probability-weighted "
              "average value. If you imagine the density as a physical mass distribution, "
              "the expectation is the balancing point — the center of mass. "
              "It is the single most important summary of a distribution.")

        definition("Expectation",
            "For a <b>discrete</b> RV: E[X] = ∑ₓ x · p(x).<br>"
            "For a <b>continuous</b> RV: E[X] = ∫₋∞^∞ x · f(x) dx.<br>"
            "The expectation exists when the sum/integral is absolutely convergent.")

        proposition("LOTUS — Law of the Unconscious Statistician",
            "To compute E[g(X)], you do <b>not</b> need the distribution of g(X). Simply:<br><br>"
            "E[g(X)] = ∑ₓ g(x)·p(x)  [discrete]  or  ∫g(x)·f(x) dx  [continuous].<br><br>"
            "Example: E[X²] = ∫x² f(x) dx directly — no need to find the distribution of X².")

        proposition("Linearity of Expectation",
            "E[aX + b] = aE[X] + b.  More generally: E[∑ᵢ cᵢXᵢ] = ∑ᵢ cᵢE[Xᵢ].<br><br>"
            "<b>This holds regardless of dependence.</b> The Xᵢ need not be independent. "
            "This is perhaps the most used identity in probability.")

        keyidea("Linearity of expectation is extraordinarily powerful. To find E[Binomial(n,p)], "
                "write X = X₁ + ··· + Xₙ with Xᵢ ~ Bernoulli(p). Then E[X] = nE[X₁] = np. "
                "No calculation. Same trick works for E[hypergeometric], E[negative Binomial], "
                "and many others. If you can decompose X into simpler pieces, just add the expectations.")

        divider()
        sec("Variance — Spread Around the Mean")
        definition("Variance and Standard Deviation",
            "Var(X) = E[(X − E[X])²] = E[X²] − (E[X])²  (computational formula).<br>"
            "Var(aX + b) = a²·Var(X).  The constant b shifts the mean but does not affect spread.<br>"
            "Standard deviation σ(X) = √Var(X). Same units as X.")

        definition("Covariance and Correlation",
            "Cov(X, Y) = E[XY] − E[X]E[Y].  Properties:<br>"
            "<ul><li>Cov(X, X) = Var(X)</li>"
            "<li>Cov(aX, Y) = a·Cov(X, Y)</li>"
            "<li>Cov(X, Y+Z) = Cov(X, Y) + Cov(X, Z)  (bilinearity)</li>"
            "<li>If X, Y independent: Cov(X, Y) = 0.  The converse is <b>false</b> in general.</li>"
            "</ul>"
            "Var(∑ᵢXᵢ) = ∑ᵢVar(Xᵢ) + 2∑_{i&lt;j}Cov(Xᵢ, Xⱼ).  Independence makes the cross-terms vanish.")

    # ── §5 ────────────────────────────────────────────────────────────────────
    with tabs[4]:
        sec("Moment Generating Functions")
        prose("The moment generating function is a transform that encodes all moments of a "
              "distribution in a single analytic function. It is the 'fingerprint' of a "
              "distribution: two random variables with the same MGF (on an open set containing 0) "
              "have identical distributions. The crucial algebraic property is that MGFs "
              "<em>multiply</em> under convolution.")

        definition("MGF",
            "M_X(t) = E[e<sup>tX</sup>] for t in an open interval containing 0.<br>"
            "Moments: M<sup>(n)</sup>(0) = E[Xⁿ] — the n-th derivative at 0 gives the n-th moment.")

        proposition("Key Properties",
            "<ul><li>If X, Y independent: M_{X+Y}(t) = M_X(t) · M_Y(t)</li>"
            "<li>M_X(t) = M_Y(t) on an open set ⟹ X and Y have the same distribution</li>"
            "<li>M_{aX+b}(t) = e<sup>bt</sup> · M_X(at)</li></ul>")

        example("Sum of Independent Poissons",
            "X ~ Poisson(λ), Y ~ Poisson(μ), independent.<br>"
            "M_{X+Y}(t) = M_X(t)·M_Y(t) = exp{λ(e<sup>t</sup>−1)} · exp{μ(e<sup>t</sup>−1)} "
            "= exp{(λ+μ)(e<sup>t</sup>−1)}.<br>"
            "This is the MGF of Poisson(λ+μ). Therefore X+Y ~ Poisson(λ+μ). "
            "Comparing MGFs is often much faster than direct convolution.")

        divider()
        sec("The CDF Method and Convolution")
        prose("When we form a new random variable Y = g(X), we need to find Y's distribution. "
              "The <b>CDF method</b> is systematic: compute F_Y(y) = P(Y ≤ y) = P(g(X) ≤ y) "
              "using the known distribution of X, then differentiate to get f_Y.")

        prose("For <b>sums</b> Y = X₁ + X₂ of independent continuous random variables, "
              "the density of Y is the convolution: f_Y(y) = ∫f_{X₁}(x)·f_{X₂}(y−x) dx. "
              "MGFs are often faster: M_Y(t) = M_{X₁}(t)·M_{X₂}(t), then identify the MGF.")

    # ── §6 ────────────────────────────────────────────────────────────────────
    with tabs[5]:
        sec("Probability Inequalities")
        prose("Sometimes we cannot compute a probability exactly but can bound it using "
              "only summary statistics like the mean or variance. These inequalities are "
              "coarse but universal — they hold for <em>any</em> distribution.")

        proposition("Markov's Inequality",
            "For any non-negative RV X and any a > 0:<br><br>"
            "<b>P(X ≥ a) ≤ E[X] / a</b><br><br>"
            "Proof: E[X] = E[X·1_{X&lt;a}] + E[X·1_{X≥a}] ≥ 0 + a·P(X≥a). Divide by a. ∎<br><br>"
            "It is tight: take X = 0 with prob 1−1/a and X = a with prob 1/a. "
            "Then P(X≥a) = 1/a = E[X]/a.")

        proposition("Chebyshev's Inequality",
            "For any RV with mean μ and variance σ²:<br><br>"
            "<b>P(|X − μ| ≥ a) ≤ σ² / a²</b><br><br>"
            "Setting a = kσ: P(|X−μ| ≥ kσ) ≤ 1/k². At most 1/4 of mass beyond 2σ, "
            "at most 1/9 beyond 3σ — regardless of the distribution's shape.")

        divider()
        sec("The Law of Large Numbers and the Central Limit Theorem")
        prose("These two results are the pillars of statistical inference. The LLN says "
              "sample averages converge; the CLT says what distribution they converge to.")

        theorem("Strong Law of Large Numbers (SLLN)",
            "Let X₁, X₂, … be i.i.d. with E[X₁] = μ. "
            "Then X̄ₙ = (1/n)∑ᵢXᵢ → μ <b>almost surely</b>.<br><br>"
            "The time-average of i.i.d. observations converges to the true mean with probability 1. "
            "This is why simulation converges: averaging more replications gives a better estimate.")

        theorem("Central Limit Theorem (CLT)",
            "Let X₁, X₂, … be i.i.d. with mean μ and variance σ² ∈ (0, ∞). Then:<br><br>"
            "(∑ᵢXᵢ − nμ) / (σ√n) → N(0, 1)  in distribution.<br><br>"
            "No matter the shape of the Xᵢ distribution, the standardized sum is approximately "
            "standard normal for large n. Equivalently, X̄ₙ ≈ N(μ, σ²/n).")

        keyidea("The CLT is the reason the Normal distribution appears everywhere. "
                "Whenever a quantity is the sum of many small, independent contributions "
                "(measurement errors, returns on a portfolio, noise in a system), "
                "it will be approximately Normal — regardless of the individual terms.")

    # ── Lab ───────────────────────────────────────────────────────────────────
    with tabs[6]:
        lab_header("Central Limit Theorem — Convergence Demo")
        col1, col2 = st.columns([1, 2])
        with col1:
            src = st.selectbox("Source distribution",
                ["Exponential(1)", "Bernoulli(0.3)", "Uniform(0,1)"])
            n_clt = st.slider("Sample size n", 1, 200, 30)
        with col2:
            np.random.seed(42)
            if "Exp" in src:
                raw = np.random.exponential(1, (4000, n_clt))
                mu_t, sig_t = 1.0, 1.0
            elif "Bernoulli" in src:
                raw = np.random.binomial(1, 0.3, (4000, n_clt)).astype(float)
                mu_t, sig_t = 0.3, np.sqrt(0.21)
            else:
                raw = np.random.uniform(0, 1, (4000, n_clt))
                mu_t, sig_t = 0.5, 1/np.sqrt(12)
            zs = (raw.mean(1) - mu_t) / (sig_t / np.sqrt(n_clt))
            xn = np.linspace(-4.5, 4.5, 300)
            fig = go.Figure()
            fig.add_trace(go.Histogram(x=zs, histnorm='probability density', nbinsx=60,
                opacity=0.75, marker_color=PCOL[0], name="Standardized means"))
            fig.add_trace(go.Scatter(x=xn, y=sps.norm.pdf(xn), name="N(0,1)",
                line=dict(color=PCOL[1], width=2.5)))
            fig.update_layout(title=f"CLT: source={src}, n={n_clt}",
                xaxis_title="z-score", yaxis_title="Density", **PL, height=350)
            st.plotly_chart(fig, use_container_width=True)
        keyidea(f"Even with a highly skewed source ({src}), the sample means standardize "
                f"to near-N(0,1) by n = {n_clt}. Try n=1 vs n=100 to see the convergence. "
                f"The convergence is faster for symmetric distributions (Uniform).")


def chapter3():
    ch_header("Chapter 3", "Conditional Expectation",
              "The single most powerful computational tool in all of probability")

    tabs = st.tabs(["§1  Conditional Distributions", "§2  Tower Property",
                    "§3  Recursions & Random Sums", "§4  Conditional Variance", "🔬 Lab"])

    with tabs[0]:
        sec("Conditional Distributions")
        prose("When we condition on an event, all probabilities update. When we condition "
              "on the value of a random variable, the entire <em>distribution</em> of "
              "another random variable updates. The result is a conditional distribution.")

        definition("Conditional PMF",
            "For jointly discrete (X, Y) with P(Y=y) > 0:<br><br>"
            "p_{X|Y}(x|y) = P(X=x, Y=y) / P(Y=y)<br><br>"
            "This is a valid PMF in x for each fixed y. Think of it as the distribution "
            "of X restricted to the subpopulation where Y = y.")

        definition("Conditional Density",
            "For jointly continuous (X, Y) with f_Y(y) > 0:<br><br>"
            "f_{X|Y}(x|y) = f_{X,Y}(x,y) / f_Y(y)<br><br>"
            "where f_Y(y) = ∫f_{X,Y}(x,y)dx is the marginal density of Y.")

        definition("Conditional Expectation",
            "E[X | Y=y] = ∑ₓ x·P(X=x|Y=y)  [discrete]  or  ∫x·f_{X|Y}(x|y)dx  [continuous].<br><br>"
            "This is a <b>number</b> — it depends on the specific value y.")

        keyidea("The crucial distinction: <b>E[X|Y=y] is a number</b> for each fixed y. "
                "But <b>E[X|Y] is a random variable</b> — it is the function g(Y) where "
                "g(y) = E[X|Y=y]. When Y is random, E[X|Y] is random too. "
                "This distinction underpins the tower property.")

    with tabs[1]:
        sec("The Tower Property — Conditioning as a Strategy")
        prose("The tower property is the most-used theorem in probability computation. "
              "It says: if you want E[X] but cannot compute it directly, you can introduce "
              "an auxiliary variable Y, compute E[X|Y] (often much easier), and then "
              "average that result over Y. Choosing Y wisely is the entire art.")

        theorem("Law of Total Expectation (Tower Property)",
            "For any integrable X and any random variable Y:<br><br>"
            "<b>E[X] = E[E[X|Y]]</b><br><br>"
            "For discrete Y: E[X] = ∑_y E[X|Y=y] · P(Y=y).<br>"
            "For continuous Y: E[X] = ∫E[X|Y=y] · f_Y(y) dy.")

        prose("The best choices for the conditioning variable Y are:")
        st.markdown("""
- **First step / first trial:** condition on what happens at time 1
- **Type or class:** condition on which group an item belongs to
- **A natural count:** condition on N when you have a random sum X₁+···+X_N
- **First event:** condition on the time or type of the first event""")

        example("Expected Number of Trials for First Success (Tower Property)",
            "Let N be the number of trials until first success, P(success) = p. "
            "Let A = {first trial succeeds}. Condition on A:<br><br>"
            "E[N] = E[N|A]·P(A) + E[N|Aᶜ]·P(Aᶜ)<br>"
            "= 1·p + (1 + E[N])·(1−p)   ← restart after one failed trial<br>"
            "= p + (1−p) + (1−p)E[N]<br>"
            "Solving: p·E[N] = 1, so <b>E[N] = 1/p</b>.")

        example("The Trapped Miner",
            "A miner chooses among 3 doors equally. Door 1: freedom in 2 hr. "
            "Door 2: returns to start in 3 hr. Door 3: returns in 5 hr. Let T = time to freedom.<br><br>"
            "E[T] = (1/3)·2 + (1/3)·(3 + E[T]) + (1/3)·(5 + E[T])<br>"
            "= 2/3 + 1 + E[T]/3 + 5/3 + E[T]/3 = 10/3 + (2/3)E[T]<br>"
            "Solving: (1/3)E[T] = 10/3, so <b>E[T] = 10 hours</b>.")

    with tabs[2]:
        sec("First-Step Recursions and Random Sums")
        prose("The tower property applied with Y = 'first step' gives a system of linear "
              "equations for expected values of hitting times, passage times, and related "
              "quantities. This technique, called the <b>first-step analysis</b> or "
              "<b>restart trick</b>, is the standard tool for computing expected durations "
              "in Markov chains and random walks.")

        example("k Consecutive Successes",
            "Let Mₖ = expected trials until k consecutive successes, each with probability p. "
            "Condition on where the first failure occurs in the initial run:<br><br>"
            "• With prob p^k: first k trials all succeed → done in k steps.<br>"
            "• With prob (1−p)pʲ⁻¹ for j=1,…,k: j−1 successes, then failure at trial j → restart in j steps.<br><br>"
            "This gives a recursion that solves to Mₖ = 1/p + 1/p² + ··· + 1/pᵏ.")

        proposition("Wald's Identity — Mean of a Random Sum",
            "Let S = X₁ + ··· + X_N where N ≥ 0 is integer-valued, independent of the i.i.d. "
            "Xᵢ (mean μ). Then: <b>E[S] = E[N] · μ</b>.<br><br>"
            "Proof via tower: E[S] = E[E[S|N]] = E[N·μ] = μ·E[N]. ∎<br><br>"
            "Example: If customers arrive as N ~ Poisson(λt) and each spends an i.i.d. amount "
            "with mean μ, total revenue E[S] = λt·μ. The count and amount separate cleanly.")

        example("Poisson Splitting via Tower Property",
            "N ~ Poisson(λ). Given N=n, each count is type I with prob p, independently. "
            "Let N₁ = number of type I, N₂ = N − N₁ = type II.<br><br>"
            "E[N₁] = E[E[N₁|N]] = E[Np] = p·E[N] = pλ.<br>"
            "Var(N₁): Using law of total variance gives Var(N₁) = pλ as well (Poisson!).<br><br>"
            "In fact N₁ ~ Poisson(pλ) and N₂ ~ Poisson((1−p)λ), independently — proved in Chapter 5.")

    with tabs[3]:
        sec("Conditional Variance and the Law of Total Variance")
        prose("Just as E[X|Y] is the conditional mean, Var(X|Y=y) is the conditional variance "
              "of X given Y=y. The law of total variance decomposes the total uncertainty in X "
              "into two parts: the average uncertainty <em>within</em> each group, and the "
              "spread of the group means <em>between</em> groups.")

        definition("Conditional Variance",
            "Var(X|Y=y) = E[(X − E[X|Y=y])² | Y=y] = E[X²|Y=y] − (E[X|Y=y])².")

        theorem("Law of Total Variance (Eve's Law)",
            "<b>Var(X) = E[Var(X|Y)] + Var(E[X|Y])</b><br><br>"
            "<ul><li>E[Var(X|Y)]: average within-group variance — unexplained by Y</li>"
            "<li>Var(E[X|Y]): variance of group means — explained by Y</li></ul>"
            "This decomposition is the statistical foundation of ANOVA. "
            "The better Y predicts X, the larger Var(E[X|Y]) and the smaller E[Var(X|Y)].")

        proposition("Variance of a Random Sum",
            "S = X₁ + ··· + X_N, N independent of i.i.d. Xᵢ (mean μ, var σ²):<br><br>"
            "<b>Var(S) = E[N]·σ² + μ²·Var(N)</b><br><br>"
            "When N is deterministic (constant n): Var(S) = n·σ². "
            "The extra term μ²·Var(N) captures the additional randomness from the random count.")

    with tabs[4]:
        lab_header("Law of Total Variance — Visual Decomposition")
        col1, col2 = st.columns([1, 2])
        with col1:
            q = st.slider("P(Y=1)", 0.01, 0.99, 0.40, 0.01)
            m = st.slider("Mean of group Y=1 (group Y=0 has mean 0)", -4.0, 4.0, 2.0, 0.1)
            within = 1.0  # both groups have variance 1
            between = q*(1-q)*m**2
            total = within + between
            st.metric("E[Var(X|Y)] — within-group", f"{within:.3f}")
            st.metric("Var(E[X|Y]) — between-group", f"{between:.3f}")
            st.metric("Total Var(X)", f"{total:.3f}")
            st.metric("Explained fraction", f"{between/total:.1%}")
        with col2:
            xs = np.linspace(-6, m+5, 500)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=xs, y=sps.norm.pdf(xs, 0, 1)*(1-q),
                fill='tozeroy', name=f"Y=0 group (mean 0, wt={1-q:.2f})",
                opacity=0.6, line=dict(color=PCOL[0])))
            fig.add_trace(go.Scatter(x=xs, y=sps.norm.pdf(xs, m, 1)*q,
                fill='tozeroy', name=f"Y=1 group (mean {m:.1f}, wt={q:.2f})",
                opacity=0.6, line=dict(color=PCOL[1])))
            mix = (1-q)*sps.norm.pdf(xs, 0, 1) + q*sps.norm.pdf(xs, m, 1)
            fig.add_trace(go.Scatter(x=xs, y=mix, name="Marginal f_X",
                line=dict(color='black', width=2, dash='dash')))
            fig.update_layout(title="Mixture: within-group vs between-group variance",
                **PL, height=340)
            st.plotly_chart(fig, use_container_width=True)
        keyidea(f"Within-group variance is always {within:.0f} (each group has σ=1). "
                f"Between-group variance grows with the separation m = {m:.1f} between means. "
                f"Y explains {between/total:.1%} of total variance. Move the sliders to see how.")


def chapter4():
    ch_header("Chapter 4", "Markov Chains",
              "Modeling memory-less evolution: the future depends only on the present")

    tabs = st.tabs(["§1  Definition & Structure", "§2  Multi-Step Transitions",
                    "§3  Recurrence & Transience", "§4  Stationary Distributions",
                    "§5  Gambler's Ruin", "§6  Branching Processes",
                    "§7  Reversibility & MDPs", "🔬 Lab"])

    with tabs[0]:
        sec("The Markov Property")
        prose("Many systems evolve over time in a way where the future depends on the current "
              "state but — given the current state — is independent of how we got there. "
              "A queue's future depends on how many customers are waiting now, not on "
              "their arrival history. Tomorrow's weather depends on today's conditions, "
              "not on last month's. This is the <b>Markov property</b>, and it is a "
              "powerful modeling assumption that makes long-run analysis tractable.")

        definition("Markov Chain (Time-Homogeneous)",
            "A stochastic process {Xₙ}ₙ≥0 on state space S is a <b>Markov chain</b> if "
            "there exist numbers Pᵢⱼ such that for all n ≥ 0 and all states i, j, i_{n-1}, …, i₀:<br><br>"
            "P(Xₙ₊₁ = j | Xₙ = i, Xₙ₋₁ = iₙ₋₁, …, X₀ = i₀) = Pᵢⱼ<br><br>"
            "The chain is <b>time-homogeneous</b> because Pᵢⱼ does not depend on n. "
            "The matrix P = (Pᵢⱼ) is the <b>transition matrix</b>.")

        definition("Transition Matrix",
            "P = (Pᵢⱼ) is a <b>stochastic matrix</b>: each entry Pᵢⱼ ≥ 0, "
            "and each row sums to 1 (∑ⱼ Pᵢⱼ = 1). "
            "Entry Pᵢⱼ is the probability of moving from state i to state j in one step.")

        keyidea("A Markov chain is fully specified by three ingredients: "
                "(1) the state space S, (2) the transition matrix P, (3) the initial distribution P(X₀ = i). "
                "Everything about the process — long-run behavior, absorption times, stationary distributions — "
                "is encoded in P alone.")

        prose("The art of modeling with Markov chains is choosing a state description that "
              "satisfies the Markov property. The rule is: the state must contain all "
              "information about the present that is relevant to predicting the future. "
              "If the system seems to need memory of the past, enlarge the state space.")

        example("A Two-State Weather Model",
            "States: {Rain, Shine}. Transition matrix:<br>"
            "P = [[0.7, 0.3], [0.4, 0.6]]<br>"
            "(row 0 = Rain, row 1 = Shine).<br><br>"
            "P₀₁ = 0.3: if it rains today, 30% chance of sunshine tomorrow.<br>"
            "P₁₀ = 0.4: if sunny today, 40% chance of rain tomorrow.<br><br>"
            "This is a valid Markov chain: tomorrow's weather depends only on today's.")

    with tabs[1]:
        sec("Multi-Step Transitions and Chapman–Kolmogorov")
        prose("If we want to forecast two, three, or n steps ahead, we need the "
              "n-step transition probabilities. The Chapman–Kolmogorov equations give us "
              "a clean formula: the n-step probability matrix is simply the n-th power of P.")

        definition("n-Step Transition Probabilities",
            "P⁽ⁿ⁾ᵢⱼ = P(X_{k+n} = j | X_k = i), independent of k by time-homogeneity.")

        theorem("Chapman–Kolmogorov Equations",
            "For all m, n ≥ 0: P⁽ⁿ⁺ᵐ⁾ = P⁽ⁿ⁾ · P⁽ᵐ⁾.<br><br>"
            "In particular: <b>P⁽ⁿ⁾ = Pⁿ</b> (the n-th matrix power).<br><br>"
            "Proof: to go from i to j in n+m steps, pass through some state k at time n. "
            "Sum over all k: P⁽ⁿ⁺ᵐ⁾ᵢⱼ = ∑_k P⁽ⁿ⁾ᵢₖ · P⁽ᵐ⁾ₖⱼ. This is matrix multiplication.")

    with tabs[2]:
        sec("Accessibility, Classes, and Recurrence")
        prose("Not all states in a chain are alike. Some, once left, are never revisited. "
              "Others the chain returns to over and over. This <b>recurrence vs transience</b> "
              "classification is fundamental to understanding the long-run behavior of a chain.")

        definition("Accessibility and Communication",
            "State j is <b>accessible</b> from i (i → j) if P⁽ⁿ⁾ᵢⱼ > 0 for some n ≥ 0.<br>"
            "States i and j <b>communicate</b> (i ↔ j) if i → j and j → i.<br>"
            "Communication is an equivalence relation, partitioning S into <b>communicating classes</b>.")

        definition("Recurrence and Transience",
            "Let fᵢᵢ = P(∃n≥1 : Xₙ=i | X₀=i) — the probability of ever returning to i.<br><br>"
            "<ul><li>i is <b>recurrent</b> if fᵢᵢ = 1 (certain to return)</li>"
            "<li>i is <b>transient</b> if fᵢᵢ &lt; 1 (positive probability of never returning)</li></ul>"
            "Recurrence/transience are <b>class properties</b>: if i is recurrent and i ↔ j, then j is recurrent.")

        proposition("Characterization via Visit Counts",
            "State i is recurrent if and only if ∑_{n=1}^∞ P⁽ⁿ⁾ᵢᵢ = ∞.<br><br>"
            "Equivalently: a recurrent state is visited infinitely often a.s.; "
            "a transient state is visited only finitely many times a.s.")

        keyidea("In a finite, irreducible chain, ALL states are recurrent. "
                "This is because the chain cannot escape to infinity — it must eventually "
                "return to every state it has ever visited.")

        example("Pólya's Theorem — Random Walk in ℤ^d",
            "The simple symmetric random walk on ℤ^d (steps ±1 in each coordinate equally) is:<br>"
            "<ul><li><b>Recurrent</b> for d = 1 and d = 2 — returns to origin a.s.</li>"
            "<li><b>Transient</b> for d ≥ 3 — positive probability of never returning.</li></ul>"
            "Proof uses the fact that P⁽²ⁿ⁾₀₀ ≍ n^{−d/2}. The series ∑n^{−d/2} diverges for d≤2. "
            "The famous paraphrase: <em>'A drunk man will find his way home, but a drunk bird may get lost forever.'</em>")

    with tabs[3]:
        sec("Stationary Distributions and Long-Run Behavior")
        prose("For an irreducible, positive recurrent chain, the long-run fraction of time "
              "in each state converges to a unique probability vector π — the "
              "<b>stationary distribution</b>. It represents the equilibrium of the system, "
              "independent of where it started.")

        definition("Stationary Distribution",
            "A probability vector π = (πⱼ)_{j∈S} is <b>stationary</b> if:<br><br>"
            "πⱼ = ∑ᵢ πᵢ Pᵢⱼ for all j,  i.e.,  <b>π = πP</b>, with πⱼ ≥ 0 and ∑ⱼ πⱼ = 1.")

        prose("The interpretation: if the chain starts in distribution π, it stays in "
              "distribution π at all future times. Moreover, for an ergodic chain, "
              "the time average converges: (1/n)∑_{k=0}^{n-1} 1_{Xₖ=j} → πⱼ almost surely.")

        definition("Mean Return Time",
            "mⱼ = E[first return time to j | X₀=j].<br>"
            "<b>Positive recurrent:</b> mⱼ &lt; ∞. "
            "<b>Null recurrent:</b> mⱼ = ∞ (returns a.s. but infinitely slowly).<br><br>"
            "For a positive recurrent, irreducible chain: <b>πⱼ = 1/mⱼ</b>. "
            "The stationary probability is the reciprocal of the mean return time.")

        definition("Ergodic Chain",
            "A Markov chain is <b>ergodic</b> if it is irreducible, positive recurrent, and aperiodic.<br><br>"
            "For an ergodic chain: <b>lim_{n→∞} P⁽ⁿ⁾ᵢⱼ = πⱼ for all i, j</b>.<br>"
            "The n-step probabilities converge to the stationary distribution "
            "regardless of the starting state.")

        warning("There is a distinction between the long-run proportion in j "
                "(which is always πⱼ for irreducible+pos.recurrent chains) "
                "and the limit lim P⁽ⁿ⁾ᵢⱼ (which equals πⱼ only when also aperiodic). "
                "A 2-state chain with P₀₁ = P₁₀ = 1 has π = (1/2, 1/2) but "
                "P⁽ⁿ⁾₀₀ = 1 for even n and 0 for odd n — the limit doesn't exist.")

    with tabs[4]:
        sec("The Gambler's Ruin")
        prose("The gambler's ruin is one of the oldest and most instructive problems in probability. "
              "A gambler starts with fortune i and repeatedly bets: wins 1 unit with probability p, "
              "loses 1 unit with probability q = 1−p. Play stops at ruin (fortune 0) or success "
              "(fortune N). We want the probability of success and the expected duration.")

        proposition("Ruin Probabilities",
            "Let Pᵢ = P(reach N before 0 | X₀ = i). Boundary conditions: P₀ = 0, P_N = 1.<br><br>"
            "First-step conditioning: Pᵢ = p·Pᵢ₊₁ + q·Pᵢ₋₁ for 1 ≤ i ≤ N−1.<br><br>"
            "Solution:<br>"
            "<ul><li>p ≠ 1/2:  Pᵢ = [1 − (q/p)ⁱ] / [1 − (q/p)^N]</li>"
            "<li>p = 1/2:  Pᵢ = i/N</li></ul>")

        prose("A striking consequence: if p ≤ 1/2 and N → ∞ (infinitely rich adversary), "
              "then Pᵢ → 0 for any finite i. The gambler is certain to be ruined eventually "
              "against an infinitely rich opponent, even if the game is fair. "
              "Only if p > 1/2 does positive probability of survival remain.")

        proposition("Expected Duration",
            "Let mᵢ = E[steps until absorption | X₀=i]. m₀ = m_N = 0.<br><br>"
            "<ul><li>p = 1/2:  mᵢ = i(N−i)</li>"
            "<li>p ≠ 1/2:  mᵢ = i/(q−p) − N·Pᵢ/(q−p)  when q &gt; p</li></ul>")

    with tabs[5]:
        sec("Galton–Watson Branching Processes")
        prose("A branching process is a Markov chain that models population growth over "
              "discrete generations. Each individual independently produces a random number "
              "of offspring according to a fixed distribution. The total population in "
              "generation n is X_n. State 0 (extinction) is absorbing.")

        definition("Galton–Watson Process",
            "X₀ = 1 (one ancestor). Given X_n = k: X_{n+1} = Z_{n,1} + ··· + Z_{n,k} "
            "where {Z_{n,r}} are i.i.d. offspring counts with distribution {pⱼ}.<br><br>"
            "E[X_n] = μⁿ where μ = E[Z] is the mean offspring number.")

        definition("PGF and Extinction Probability",
            "G(s) = E[s^Z] = ∑_{j≥0} pⱼsʲ  (probability generating function of offspring).<br><br>"
            "The extinction probability π = P(population ever dies out | X₀=1) satisfies "
            "<b>π = G(π)</b>. It is the <b>smallest</b> fixed point of G in [0,1].")

        theorem("Extinction Criterion",
            "<ul>"
            "<li>μ = E[Z] ≤ 1:  <b>π = 1</b> — extinction is certain</li>"
            "<li>μ > 1:  <b>π ∈ (0, 1)</b> — population survives with probability 1−π</li>"
            "</ul>"
            "When μ > 1, the unique solution in [0,1) of s = G(s) gives the extinction probability. "
            "Find it graphically: where the curve y = G(s) crosses the diagonal y = s on [0,1).")

        remark("The iteration qₙ = P(X_n = 0 | X₀=1) satisfies q_{n+1} = G(qₙ), with q₀=0. "
               "Since G is convex and nondecreasing, qₙ increases to π. "
               "If μ ≤ 1, the curve G lies above the diagonal (except at s=1), so π=1. "
               "If μ > 1, G crosses the diagonal at some interior point, which is π.")

    with tabs[6]:
        sec("Time Reversibility")
        prose("When an ergodic chain runs in its stationary distribution, we can ask: "
              "does the backward-time process have the same distribution as the forward process? "
              "If so, the chain is <b>time reversible</b>. Reversibility is a powerful structural "
              "property that makes stationary distributions easy to find and verify.")

        definition("Detailed Balance",
            "An ergodic chain with stationary distribution π is <b>time reversible</b> if:<br><br>"
            "<b>πᵢ Pᵢⱼ = πⱼ Pⱼᵢ</b>  for all i, j.<br><br>"
            "These are the <b>detailed balance equations</b>. Any π satisfying them is "
            "automatically stationary (prove by summing over j). So if you can guess "
            "a solution to detailed balance, you have found the stationary distribution.")

        sec("Markov Decision Processes")
        prose("A Markov decision process (MDP) extends the Markov chain framework by allowing "
              "a controller to choose actions that influence both transitions and rewards. "
              "The goal is to find a policy — a rule for choosing actions — that maximizes "
              "total discounted reward. MDPs are the mathematical foundation of "
              "reinforcement learning.")

        definition("MDP",
            "An MDP = (S, A, P, r, γ) where S = states, A(s) = actions in state s, "
            "P(s'|s,a) = transition probabilities, r(s,a) = reward, γ ∈ (0,1) = discount factor.")

        theorem("Bellman Optimality Equations",
            "The optimal value function V*(s) = max expected discounted reward from state s:<br><br>"
            "<b>V*(s) = max_{a∈A(s)} [r(s,a) + γ ∑_{s'} P(s'|s,a) V*(s')]</b><br><br>"
            "The optimal policy: π*(s) = argmax of the right-hand side. "
            "<b>Value iteration:</b> repeatedly apply the Bellman operator until convergence. "
            "<b>Policy iteration:</b> alternate between evaluating the current policy and "
            "improving it greedily — converges in finitely many steps.")

    with tabs[7]:
        lab_header("Markov Chain Analyzer")
        col1, col2 = st.columns([1.2, 1.8])
        P_default = [[0.5, 0.4, 0.1], [0.3, 0.4, 0.3], [0.2, 0.3, 0.5]]
        labels = ["State 0", "State 1", "State 2"]
        P_rows = []
        with col1:
            st.markdown("**Enter 3×3 transition matrix (rows must sum to 1):**")
            for i in range(3):
                row_str = st.text_input(f"Row {i}", " ".join(map(str, P_default[i])), key=f"mc_{i}")
                try:
                    vals = list(map(float, row_str.split()))
                    P_rows.append(vals if len(vals)==3 and abs(sum(vals)-1)<0.01 and all(v>=0 for v in vals) else P_default[i])
                except:
                    P_rows.append(P_default[i])
        P_arr = np.array(P_rows)
        with col2:
            fig_hm = go.Figure(go.Heatmap(z=P_arr, x=labels, y=labels, colorscale="Blues",
                zmin=0, zmax=1,
                text=[[f"{P_arr[i][j]:.2f}" for j in range(3)] for i in range(3)],
                texttemplate="%{text}", textfont=dict(size=13)))
            fig_hm.update_layout(title="Transition Matrix Heatmap", **PL, height=240)
            st.plotly_chart(fig_hm, use_container_width=True)

        # Stationary distribution
        evals, evecs = np.linalg.eig(P_arr.T)
        idx = np.argmin(np.abs(evals - 1.0))
        pi = np.real(evecs[:, idx]); pi = pi / pi.sum()
        st.markdown("**Stationary distribution π and mean return times:**")
        df_pi = pd.DataFrame({
            "State": labels,
            "π (stationary prob)": [f"{p:.4f}" for p in pi],
            "Mean return time 1/πⱼ": [f"{1/p:.2f}" if p>0.001 else "∞" for p in pi]
        })
        st.dataframe(df_pi, use_container_width=True, hide_index=True)

        i0 = st.selectbox("Starting state for evolution plot", [0, 1, 2],
            format_func=lambda x: labels[x])
        T_max = 30
        d = np.zeros(3); d[i0] = 1.0
        dists = [d.copy()]
        for _ in range(T_max): d = d @ P_arr; dists.append(d.copy())
        dm = np.array(dists)
        fig_ev = go.Figure()
        for j in range(3):
            fig_ev.add_trace(go.Scatter(x=list(range(T_max+1)), y=dm[:, j],
                name=labels[j], line=dict(color=PCOL[j], width=2)))
            fig_ev.add_hline(y=pi[j], line_dash='dot', line_color=PCOL[j],
                annotation_text=f"π{j}={pi[j]:.3f}")
        fig_ev.update_layout(title=f"P(Xₙ=j | X₀={labels[i0]}) converging to π",
            xaxis_title="n", yaxis_title="Probability", **PL, height=320)
        st.plotly_chart(fig_ev, use_container_width=True)

        divider()
        lab_header("Gambler's Ruin")
        col1, col2 = st.columns([1, 2])
        with col1:
            N_gr = st.slider("Target fortune N", 5, 50, 20)
            p_gr = st.slider("Win probability p", 0.1, 0.9, 0.5, 0.01)
        with col2:
            fi = np.arange(0, N_gr+1)
            if abs(p_gr-0.5) < 1e-9:
                pw = fi / N_gr; mt = fi * (N_gr - fi)
            else:
                r = (1-p_gr)/p_gr
                denom = 1 - r**N_gr
                pw = (1 - r**fi) / denom; pw[0]=0; pw[-1]=1
                mt = np.zeros(N_gr+1)
                for i_g in range(1, N_gr):
                    mt[i_g] = i_g/(p_gr-(1-p_gr)) - N_gr/((p_gr-(1-p_gr))*denom)*(1-r**i_g)
            fig_gr = make_subplots(1, 2, subplot_titles=["P(reach N before ruin)", "E[duration]"])
            fig_gr.add_trace(go.Scatter(x=fi, y=pw, mode='lines+markers',
                line=dict(color=PCOL[0], width=2)), 1, 1)
            fig_gr.add_trace(go.Scatter(x=fi[1:-1], y=mt[1:-1], mode='lines+markers',
                line=dict(color=PCOL[1], width=2)), 1, 2)
            fig_gr.update_layout(**PL, height=300, showlegend=False)
            st.plotly_chart(fig_gr, use_container_width=True)


def chapter5():
    ch_header("Chapter 5", "The Exponential Distribution & Poisson Process",
              "Modeling random arrivals in continuous time — the cornerstone of queueing theory")

    tabs = st.tabs(["§1  Exponential Distribution", "§2  Racing Exponentials",
                    "§3  The Poisson Process", "§4  Splitting & Superposition",
                    "§5  Generalizations", "🔬 Lab"])

    with tabs[0]:
        sec("The Exponential Distribution")
        prose("The exponential distribution is the probability model for waiting times in "
              "a system with a <b>constant hazard rate</b>: the probability that an event "
              "occurs in the next small interval [t, t+h], given it hasn't occurred yet, "
              "is approximately λh — the same regardless of how long we have already waited. "
              "This constant-hazard property is precisely the memoryless property, "
              "and it makes the exponential the unique building block of "
              "continuous-time Markov chains.")

        definition("Exponential(λ)",
            "f(x) = λe<sup>−λx</sup> for x ≥ 0.  CDF: F(x) = 1 − e<sup>−λx</sup>.<br>"
            "E[X] = 1/λ.  Var(X) = 1/λ².  Coefficient of variation CV = σ/μ = 1.<br>"
            "MGF: M(t) = λ/(λ − t) for t &lt; λ.")

        proposition("The Memoryless Property — and its Uniqueness",
            "P(X > s+t | X > s) = P(X > t)  for all s, t ≥ 0.<br><br>"
            "<b>Proof:</b> P(X>s+t|X>s) = e<sup>−λ(s+t)</sup>/e<sup>−λs</sup> = e<sup>−λt</sup> = P(X>t). ✓<br><br>"
            "<b>Uniqueness:</b> Suppose G(t) = P(X>t) satisfies G(s+t)=G(s)G(t) for all s,t≥0. "
            "Setting g(t) = −ln G(t) gives g(s+t) = g(s)+g(t). "
            "The only continuous solution of this Cauchy functional equation on [0,∞) is g(t) = λt. "
            "So G(t) = e<sup>−λt</sup>, which is the Exponential. ∎")

        prose("The memoryless property is not just mathematically elegant — it is physically "
              "meaningful. A lightbulb with exponentially distributed lifetime is 'as good as new' "
              "at any moment it is still working. A component that has survived 100 hours "
              "has the same remaining lifetime distribution as a brand new one. "
              "This is why exponential lifetimes arise in reliability models with constant failure rate.")

        keyidea("The exponential is the unique continuous memoryless distribution. "
                "The geometric is the unique discrete one. Both arise from the same underlying "
                "physical premise: the system has no aging or memory.")

    with tabs[1]:
        sec("Racing Exponentials — The Minimum and the Winner")
        prose("One of the most useful structural properties of the exponential distribution is "
              "what happens when several exponential 'clocks' run simultaneously. "
              "Think of n components in parallel, each failing at rate λᵢ. "
              "The first failure occurs at time min(X₁,…,Xₙ) — and this minimum is "
              "itself exponential, with rate equal to the sum of all rates.")

        proposition("Minimum of Independent Exponentials",
            "Let X₁ ~ Exp(λ₁), …, Xₙ ~ Exp(λₙ) be independent. "
            "Let M = min{X₁, …, Xₙ}. Then:<br><br>"
            "<ul><li>M ~ Exp(λ₁ + ··· + λₙ)  (the rates add)</li>"
            "<li>P(Xᵢ = M) = λᵢ/(λ₁+···+λₙ)  (winner probability proportional to rate)</li>"
            "<li>M is <b>independent</b> of the winner identity argmin{X₁,…,Xₙ}</li></ul>")

        prose("The independence of the minimum time from the winner's identity is the "
              "key property that makes CTMC analysis tractable. Knowing <em>when</em> the "
              "first event occurs tells you nothing about <em>which</em> event occurred — "
              "the two pieces of information are independent. This is exactly what we need "
              "when analyzing continuous-time Markov chains in Chapter 6.")

        example("Three Parallel Components",
            "Components A, B, C fail at rates λ_A=1, λ_B=2, λ_C=3 per year, independently.<br>"
            "Time to first failure: M ~ Exp(1+2+3) = Exp(6). E[M] = 1/6 year ≈ 2 months.<br>"
            "P(A fails first) = 1/6.  P(B fails first) = 2/6 = 1/3.  P(C fails first) = 3/6 = 1/2.<br>"
            "Conditional on C failing first, the remaining lifetimes of A and B "
            "still have Exp(1) and Exp(2) distributions (by the memoryless property).")

    with tabs[2]:
        sec("The Poisson Process")
        prose("The Poisson process is the fundamental model for random events occurring "
              "in continuous time. It is defined by two properties: events in disjoint "
              "time intervals are independent, and the rate of events is constant. "
              "These two properties, combined with the requirement that multiple "
              "simultaneous events are impossible, force a very specific mathematical structure.")

        definition("Counting Process",
            "A process {N(t)}_{t≥0} is a <b>counting process</b> if N(t) ∈ {0,1,2,…}, "
            "N(0) = 0, N is nondecreasing, and all jumps are of size exactly +1.")

        definition("Poisson Process — Axiomatic Definition",
            "A counting process is a <b>Poisson process with rate λ</b> if:<br><br>"
            "(i) <b>Independent increments:</b> counts in disjoint time intervals are independent.<br>"
            "(ii) <b>Small-interval axioms:</b> as h ↓ 0,<br>"
            "&emsp;P(N(t+h)−N(t) = 1) = λh + o(h)<br>"
            "&emsp;P(N(t+h)−N(t) ≥ 2) = o(h)   [double events negligible]")

        theorem("N(t) ~ Poisson(λt)",
            "For a Poisson process with rate λ: N(t) ~ Poisson(λt) for all t ≥ 0.<br>"
            "More generally, N(s+t) − N(s) ~ Poisson(λt) for any s ≥ 0 — "
            "<b>stationary increments</b>: the count depends only on interval length, not position.<br><br>"
            "E[N(t)] = λt.  Var[N(t)] = λt.  The count and its variance both grow linearly with t.")

        proposition("Interarrival Times Are i.i.d. Exp(λ)",
            "Let Sₙ = time of n-th event, and Tₙ = Sₙ − S_{n−1} (n-th interarrival). "
            "Then T₁, T₂, … are i.i.d. ~ Exp(λ).<br><br>"
            "This is an equivalent definition of the Poisson process. "
            "Use counting-process properties when working with N(t); "
            "use interarrival times when working with Sₙ. Choose whichever makes the problem easier.")

        keyidea("Two equivalent views of the Poisson process: "
                "(1) Counting view: N(t) ~ Poisson(λt), independent increments. "
                "(2) Waiting-time view: interarrivals i.i.d. ~ Exp(λ). "
                "The choice of view should be driven by the problem at hand.")

    with tabs[3]:
        sec("Splitting and Superposition")
        prose("Two operations on Poisson processes preserve Poisson structure: "
              "independently classifying each event into one of k types (splitting), "
              "and merging multiple independent streams (superposition). "
              "These are the fundamental building blocks for networks of queues and "
              "for modeling complex event streams.")

        proposition("Thinning / Splitting",
            "Let {N(t)} ~ PP(λ). Classify each event independently as type I with prob p. "
            "Then N₁ ~ PP(λp) and N₂ ~ PP(λ(1−p)) are <b>independent</b> Poisson processes.<br><br>"
            "Generalizes to k types: Nᵢ ~ PP(λpᵢ), all independent.")

        proposition("Superposition",
            "N⁽¹⁾ ~ PP(λ₁) and N⁽²⁾ ~ PP(λ₂) independent ⟹ N = N⁽¹⁾+N⁽²⁾ ~ PP(λ₁+λ₂).<br><br>"
            "Given N(t) = n: the n arrivals are i.i.d. with P(type 1) = λ₁/(λ₁+λ₂) — "
            "Bernoulli labeling.")

        proposition("Order Statistics Property",
            "Given N(t) = n, the arrival times (S₁, …, S_n) have the same joint distribution as "
            "the <b>order statistics of n i.i.d. Uniform(0, t)</b> random variables.<br><br>"
            "This is the most elegant property of the Poisson process. Conditional on n arrivals, "
            "their locations are simply n uniform points scattered independently over [0,t]. "
            "Many Poisson calculations reduce to order statistics of uniforms.")

    with tabs[4]:
        sec("Generalizations of the Poisson Process")

        definition("Nonhomogeneous Poisson Process",
            "Rate λ(t) varies with time. Independent increments still hold.<br>"
            "Mean value function: m(t) = ∫₀ᵗ λ(s) ds.<br>"
            "N(t) ~ Poisson(m(t)).  N(s,t] ~ Poisson(m(t)−m(s)).<br>"
            "Interarrival times are no longer identically distributed.")

        definition("Compound Poisson Process",
            "{N(t)} ~ PP(λ). Each event brings a random mark Xᵢ (i.i.d., independent of N).<br>"
            "S(t) = X₁ + ··· + X_{N(t)}.<br><br>"
            "E[S(t)] = λt · E[X₁]  (Wald's identity).<br>"
            "<b>Var(S(t)) = λt · E[X₁²]</b>  (not λt·Var(X₁)!)<br><br>"
            "The variance formula uses the law of total variance: "
            "Var(S) = E[Var(S|N)] + Var(E[S|N]) = E[N·σ²] + Var(N·μ) = λt·σ² + λt·μ² = λt·E[X²].")

        definition("Conditional (Mixed) Poisson Process",
            "Random rate Λ ≥ 0. Given Λ = ℓ, {N(t)} ~ PP(ℓ).<br>"
            "E[N(t)] = t·E[Λ].  <b>Var(N(t)) = t·E[Λ] + t²·Var(Λ) > E[N(t)]</b>.<br><br>"
            "The variance exceeds the mean — <b>overdispersion</b>. "
            "This signature distinguishes heterogeneous Poisson data from homogeneous.")

        remark("If observed count data has sample variance much larger than the sample mean, "
               "the simple Poisson model is likely mis-specified. A mixed Poisson or "
               "negative Binomial model (which also allows overdispersion) may fit better.")

    with tabs[5]:
        lab_header("Poisson Process Sample Path Simulator")
        col1, col2 = st.columns([1, 2])
        with col1:
            lam = st.slider("Rate λ", 0.5, 15.0, 5.0, 0.5)
            T   = st.slider("Time horizon T", 1.0, 20.0, 5.0, 0.5)
            seed = st.number_input("Random seed", 0, 999, 42, 1)
        with col2:
            np.random.seed(int(seed))
            n_ev = np.random.poisson(lam*T)
            arr_times = sorted(np.random.uniform(0, T, n_ev))
            t_path = [0]+[t for t in arr_times for _ in range(2)]+[T]
            n_path = [0]+[j for i,_ in enumerate(arr_times) for j in (i, i+1)]+[n_ev]
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=t_path, y=n_path, mode='lines',
                line=dict(color=PCOL[0], width=2.5, shape='hv'), name="N(t)"))
            fig.add_trace(go.Scatter(x=arr_times, y=list(range(1, len(arr_times)+1)),
                mode='markers', marker=dict(color=PCOL[1], size=7), name="Events"))
            fig.add_trace(go.Scatter(x=[0, T], y=[0, lam*T], mode='lines',
                line=dict(dash='dash', color='gray', width=1.5), name="E[N(t)]=λt"))
            fig.update_layout(title=f"PP(λ={lam}): {n_ev} events in [0, {T}]",
                xaxis_title="t", yaxis_title="N(t)", **PL, height=340)
            st.plotly_chart(fig, use_container_width=True)
        col3, col4 = st.columns(2)
        col3.metric("Events observed", n_ev)
        col4.metric("Expected λT", f"{lam*T:.1f}")

        divider()
        lab_header("Memoryless Property — Verification")
        col1, col2 = st.columns([1, 2])
        with col1:
            lam2 = st.slider("Rate λ ", 0.1, 5.0, 1.0, 0.1)
            s_mem = st.slider("Already waited s", 0.0, 5.0, 1.0, 0.1)
            t_mem = st.slider("Additional time t", 0.1, 5.0, 1.0, 0.1)
            pa = np.exp(-lam2*t_mem)
            pb = np.exp(-lam2*(s_mem+t_mem))/np.exp(-lam2*s_mem)
            st.metric("P(X > t)", f"{pa:.6f}")
            st.metric("P(X > s+t | X > s)", f"{pb:.6f}")
            st.success("They are identical — the past s is irrelevant.")
        with col2:
            xs = np.linspace(0, max(8/lam2, s_mem+t_mem+2), 400)
            fig2 = go.Figure()
            fig2.add_trace(go.Scatter(x=xs, y=np.exp(-lam2*xs),
                name="P(X>t) unconditional", line=dict(color=PCOL[0], width=2)))
            xs2 = xs[xs >= s_mem]
            fig2.add_trace(go.Scatter(x=xs2, y=np.exp(-lam2*(xs2-s_mem)),
                name=f"P(X>t | X>{s_mem:.1f}) — shifted copy",
                line=dict(color=PCOL[1], width=2, dash='dash')))
            fig2.add_vline(x=s_mem, line_dash='dot', annotation_text=f"s={s_mem:.1f}")
            fig2.update_layout(title="Survival function — memoryless means the shape never changes",
                xaxis_title="t", yaxis_title="P(X>t)", **PL, height=310)
            st.plotly_chart(fig2, use_container_width=True)


def chapter6():
    ch_header("Chapter 6", "Continuous-Time Markov Chains",
              "Markov chains in continuous time — the foundation of queueing theory")

    tabs = st.tabs(["§1  CTMC Basics", "§2  Birth–Death Processes",
                    "§3  Kolmogorov Equations", "§4  Steady State & Little's Law",
                    "§5  Time Reversibility", "🔬 Lab"])

    with tabs[0]:
        sec("From Discrete Steps to Continuous Time")
        prose("Chapter 4 modeled systems that evolve in discrete steps: from one state to "
              "another at each time-step. But many real systems change at random moments, "
              "not at fixed times: a machine fails at a random instant, a customer arrives "
              "at an unpredictable moment, a chemical reaction fires at a random time. "
              "A <b>continuous-time Markov chain</b> retains the Markov property — the "
              "future depends only on the present state — but the time axis is now continuous.")

        definition("Continuous-Time Markov Chain",
            "A process {X(t), t≥0} on state space S is a <b>CTMC</b> if for all s, t ≥ 0:<br><br>"
            "P(X(t+s)=j | X(s)=i, {X(u): 0≤u&lt;s}) = P(X(t+s)=j | X(s)=i)<br><br>"
            "The chain is <b>time-homogeneous</b>: this probability depends only on t (elapsed time), "
            "not on s (current time).")

        prose("The key structural fact about CTMCs follows from the Markov property plus "
              "the continuous-time version of memorylessness. When the chain enters state i, "
              "it has 'no memory' of how it got there — so the remaining time in state i "
              "has the same distribution as the original holding time. The only continuous "
              "distribution with this property is the exponential.")

        proposition("Holding Times Are Exponential",
            "For a time-homogeneous CTMC, each state i has an associated rate vᵢ > 0 such that "
            "the time spent in state i before transitioning is Tᵢ ~ Exp(vᵢ).<br><br>"
            "E[Tᵢ] = 1/vᵢ — the faster the rate, the shorter the holding time.")

        keyidea("A CTMC is completely described by: "
                "(1) rates vᵢ — how fast the chain leaves state i, "
                "(2) jump probabilities Pᵢⱼ — where it goes when it leaves. "
                "These combine into the <b>instantaneous transition rates</b> qᵢⱼ = vᵢ·Pᵢⱼ. "
                "The holding time and the next destination are <b>independent</b>.")

        definition("Instantaneous Transition Rates",
            "qᵢⱼ = vᵢ · Pᵢⱼ  for i ≠ j.  This is the rate of direct transitions i → j.<br>"
            "vᵢ = ∑_{j≠i} qᵢⱼ  (total rate out of state i).<br><br>"
            "Small-time: P(X goes i→j in (t, t+h]) ≈ qᵢⱼ·h as h ↓ 0.")

    with tabs[1]:
        sec("Birth–Death Processes")
        prose("A birth–death process is a CTMC on {0, 1, 2, …} where the state can only "
              "move to adjacent neighbors: state n can jump to n+1 (a 'birth') at rate λₙ, "
              "or to n−1 (a 'death') at rate μₙ. This simple structure describes queues, "
              "population dynamics, and many biological models.")

        definition("Birth–Death Process",
            "CTMC on {0, 1, 2, …} with transitions:<br>"
            "<ul><li>n → n+1 at rate λₙ  (birth rate in state n)</li>"
            "<li>n → n−1 at rate μₙ  (death rate in state n), with μ₀ = 0</li></ul>")

        prose("The most important special cases are:")
        st.markdown("""
- **M/M/1 queue:** λₙ = λ (all n), μₙ = μ (n ≥ 1). Single server, Poisson arrivals, exponential service. Traffic intensity ρ = λ/μ. **Stable only if ρ < 1.**
- **M/M/s queue:** λₙ = λ, μₙ = min(n, s)·μ. s parallel servers. Stable if λ < sμ.
- **Yule process:** λₙ = nλ, μₙ = 0. Each individual reproduces at rate λ. Pure growth — no deaths.
- **Machine repair:** M machines each fail at rate λ, one repairman fixes at rate μ.
        """)

    with tabs[2]:
        sec("The Kolmogorov Equations — ODEs for Pᵢⱼ(t)")
        prose("In discrete time, multi-step probabilities come from matrix powers: P⁽ⁿ⁾ = Pⁿ. "
              "In continuous time, the transition probability functions Pᵢⱼ(t) satisfy a "
              "system of ordinary differential equations — the Kolmogorov equations. "
              "These are the continuous-time analog of matrix multiplication.")

        theorem("Kolmogorov Backward Equations",
            "P'ᵢⱼ(t) = −vᵢ Pᵢⱼ(t) + ∑_{k≠i} qᵢₖ Pₖⱼ(t)<br><br>"
            "Derivation: write Pᵢⱼ(t+h) = ∑_k Pᵢₖ(h)Pₖⱼ(t) via Chapman–Kolmogorov. "
            "Substitute Pᵢᵢ(h) ≈ 1−vᵢh and Pᵢₖ(h) ≈ qᵢₖh for k≠i. Divide by h and let h↓0.")

        theorem("Kolmogorov Forward Equations",
            "P'ᵢⱼ(t) = −vⱼ Pᵢⱼ(t) + ∑_{k≠j} qₖⱼ Pᵢₖ(t)<br><br>"
            "These differentiate with respect to the terminal state j.")

        theorem("Matrix Exponential Solution",
            "Define the <b>generator matrix</b> R: Rᵢⱼ = qᵢⱼ (i≠j), Rᵢᵢ = −vᵢ. Rows sum to 0.<br><br>"
            "Both equations reduce to <b>P'(t) = R·P(t) = P(t)·R</b>.<br>"
            "Unique solution: <b>P(t) = e^{Rt} = ∑_{n=0}^∞ (Rt)ⁿ/n!</b>")

        example("Two-State CTMC — Machine Up/Down",
            "State 0 = working (fails at rate λ). State 1 = broken (repairs at rate μ).<br>"
            "Generator: R = [−λ, λ; μ, −μ].  Eigenvalues: 0 and −(λ+μ).<br><br>"
            "Exact solution:<br>"
            "P₀₀(t) = μ/(λ+μ) + λ/(λ+μ)·e<sup>−(λ+μ)t</sup><br>"
            "P₀₁(t) = λ/(λ+μ)·(1 − e<sup>−(λ+μ)t</sup>)<br><br>"
            "As t→∞: P₀₀(t) → μ/(λ+μ) = long-run fraction of time the machine works.")

    with tabs[3]:
        sec("Limiting Probabilities and the Steady State")
        prose("Under mild conditions (irreducible, positive recurrent), Pᵢⱼ(t) → Pⱼ as t→∞, "
              "independent of the starting state i. These limiting probabilities describe "
              "the long-run average behavior of the system.")

        theorem("Global Balance Equations",
            "Limiting probabilities {Pⱼ} satisfy (when they exist):<br><br>"
            "<b>vⱼ · Pⱼ = ∑_{k≠j} Pₖ qₖⱼ</b>  for all j,  plus  ∑ⱼ Pⱼ = 1.<br><br>"
            "Interpretation: rate of flow <em>out of</em> state j = rate of flow <em>into</em> state j.")

        proposition("Local Balance for Birth–Death",
            "For birth–death processes, global balance simplifies to:<br><br>"
            "<b>λₙ Pₙ = μₙ₊₁ Pₙ₊₁</b>  for all n ≥ 0.<br><br>"
            "Solving by telescoping: P_n = (λ₀λ₁···λₙ₋₁)/(μ₁μ₂···μₙ) · P₀.")

        proposition("M/M/1 Steady-State Distribution",
            "For the M/M/1 queue with ρ = λ/μ &lt; 1:<br><br>"
            "<b>Pₙ = (1 − ρ)·ρⁿ</b>  for n = 0, 1, 2, …  (geometric distribution on {0,1,2,…})<br><br>"
            "Performance metrics (Little's Law: L = λW):<br>"
            "L = ρ/(1−ρ),  L_q = ρ²/(1−ρ),  W = 1/(μ−λ),  W_q = λ/(μ(μ−λ))")

        prose("Little's Law L = λW is a universal relationship between average queue length L, "
              "arrival rate λ, and average sojourn time W. It requires only stationarity — "
              "it holds for any queuing system in steady state, regardless of the arrival "
              "or service distributions. It is one of the few truly robust results in queueing theory.")

        warning("If ρ = λ/μ ≥ 1, the M/M/1 queue is <b>unstable</b>: the queue length grows "
                "without bound and no steady state exists. "
                "The server cannot keep up with arrivals on average.")

    with tabs[4]:
        sec("Time Reversibility for CTMCs")
        prose("An ergodic CTMC running in stationarity generates a backward-time process "
              "that is also a CTMC. If the backward process has the same transition rates "
              "as the forward process, we say the chain is <b>time reversible</b>. "
              "Reversible CTMCs have stationary distributions that can often be found "
              "by inspection rather than by solving a system of equations.")

        definition("Detailed Balance (CTMC)",
            "An ergodic CTMC is <b>time reversible</b> if its limiting probabilities {Pᵢ} satisfy:<br><br>"
            "<b>Pᵢ qᵢⱼ = Pⱼ qⱼᵢ</b>  for all i ≠ j.<br><br>"
            "These are the CTMC detailed balance equations. Any solution is automatically "
            "the stationary distribution.")

        proposition("Every Birth–Death Process is Time Reversible",
            "For birth–death chains, local balance λₙPₙ = μₙ₊₁Pₙ₊₁ is exactly the "
            "detailed balance equation. So every ergodic birth–death chain is reversible.")

        theorem("Burke's Theorem",
            "For an M/M/s queue in steady state:<br>"
            "(i) The departure process is Poisson with rate λ.<br>"
            "(ii) At any time t, the number in system N(t) is independent of the "
            "departure times before t.<br><br>"
            "This means the output of one M/M/s queue can feed into another as a "
            "Poisson arrival stream — enabling exact analysis of tandem queues.")

        proposition("Truncation Preserves Reversibility",
            "If a reversible CTMC is truncated to a subset A (discard transitions out of A), "
            "the truncated chain is also reversible, with stationary distribution "
            "P^A_j = Pⱼ / ∑_{i∈A} Pᵢ for j ∈ A.")

    with tabs[5]:
        lab_header("Two-State CTMC — Exact Transient Solution")
        col1, col2 = st.columns([1, 2])
        with col1:
            lam = st.slider("Failure rate λ", 0.1, 5.0, 1.0, 0.1)
            mu  = st.slider("Repair rate μ", 0.1, 5.0, 2.0, 0.1)
            pi0 = mu/(lam+mu); pi1 = lam/(lam+mu)
            st.metric("P₀ = μ/(λ+μ) — long-run P(working)", f"{pi0:.3f}")
            st.metric("P₁ = λ/(λ+μ) — long-run P(broken)",  f"{pi1:.3f}")
            st.metric("E[time working] = 1/λ", f"{1/lam:.2f}")
            st.metric("E[repair time]  = 1/μ", f"{1/mu:.2f}")
        with col2:
            ts = np.linspace(0, 6, 300)
            P00 = pi0 + pi1*np.exp(-(lam+mu)*ts)
            P01 = pi1*(1 - np.exp(-(lam+mu)*ts))
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=ts, y=P00, name="P₀₀(t) — still/back to working",
                line=dict(color=PCOL[2], width=2.5)))
            fig.add_trace(go.Scatter(x=ts, y=P01, name="P₀₁(t) — broke down",
                line=dict(color=PCOL[1], width=2.5)))
            fig.add_hline(y=pi0, line_dash='dot', line_color=PCOL[2],
                annotation_text=f"steady state P₀={pi0:.3f}")
            fig.update_layout(title="Transient P(t) converges to steady state exponentially",
                xaxis_title="t", yaxis_title="Probability", **PL, height=320)
            st.plotly_chart(fig, use_container_width=True)

        divider()
        lab_header("M/M/1 Queue Dashboard")
        col1, col2 = st.columns([1, 2])
        with col1:
            lam_q = st.slider("Arrival rate λ", 0.1, 9.9, 3.0, 0.1)
            mu_q  = st.slider("Service rate μ", 0.1, 10.0, 4.0, 0.1)
            rho = lam_q/mu_q
        with col2:
            if rho < 1:
                L  = rho/(1-rho); Lq = rho**2/(1-rho)
                W  = 1/(mu_q-lam_q); Wq = lam_q/(mu_q*(mu_q-lam_q))
                cols = st.columns(4)
                cols[0].metric("ρ = λ/μ", f"{rho:.3f}")
                cols[1].metric("L (in system)", f"{L:.2f}")
                cols[2].metric("Lq (in queue)", f"{Lq:.2f}")
                cols[3].metric("W (sojourn)", f"{W:.3f}")
                ns = np.arange(0, min(40, int(np.log(0.001)/np.log(rho))+5))
                pn = (1-rho)*rho**ns
                fig2 = go.Figure(go.Bar(x=ns, y=pn, marker_color=PCOL[0]))
                fig2.update_layout(title=f"P_n = (1−ρ)ρⁿ, ρ={rho:.3f}",
                    xaxis_title="n (customers in system)", yaxis_title="Pₙ",
                    **PL, height=270)
                st.plotly_chart(fig2, use_container_width=True)
                prose(f"With λ={lam_q} and μ={mu_q}: the server is busy {rho:.1%} of the time. "
                      f"On average {L:.2f} customers are in the system and each spends {W:.3f} "
                      f"time units in total (queue + service). "
                      f"The queue alone absorbs {Lq:.2f} customers on average.")
            else:
                st.error(f"ρ = {rho:.3f} ≥ 1 — Queue is UNSTABLE. No steady state exists.")
                prose("When arrival rate λ meets or exceeds service rate μ, the server "
                      "cannot keep up on average. The queue grows without bound and the "
                      "system never reaches equilibrium. Increase μ or decrease λ.")


# ─────────────────────────────────────────────────────────────────────────────
# SIDEBAR & ROUTING
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🎲 ISE 5414 Study Hub")
    st.markdown("---")
    page = st.radio("Navigate to", [
        "🏠 Home",
        "📘 Ch 1: Probability Theory",
        "📗 Ch 2: Random Variables",
        "📙 Ch 3: Conditional Expectation",
        "📕 Ch 4: Markov Chains",
        "📓 Ch 5: Exponential & Poisson",
        "📔 Ch 6: CTMCs",
    ])
    st.markdown("---")
    st.caption("All content from course notes Chapters 1–6 (based on Ross textbook).")

# ─────────────────────────────────────────────────────────────────────────────
# MAIN DISPATCH
# ─────────────────────────────────────────────────────────────────────────────
if "Home" in page:
    show_home()
elif "Ch 1" in page:
    chapter1()
elif "Ch 2" in page:
    chapter2()
elif "Ch 3" in page:
    chapter3()
elif "Ch 4" in page:
    chapter4()
elif "Ch 5" in page:
    chapter5()
elif "Ch 6" in page:
    chapter6()
