import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
import pandas as pd
from scipy import stats
from scipy.special import gamma as gamma_func, factorial
import warnings
warnings.filterwarnings('ignore')

# ─── PAGE CONFIG ─────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ISE 5034 Study Hub",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─── CSS ─────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* Force text color in all colored boxes */
.def-box, .thm-box, .key-box, .ex-box, .warn-box, .tip-box, .formula-box {
    color: #0f172a !important;
    padding: 16px 20px;
    border-radius: 10px;
    margin: 10px 0 16px 0;
    font-size: 0.97rem;
    line-height: 1.7;
}
.def-box *, .thm-box *, .key-box *, .ex-box *, .warn-box *, .tip-box *, .formula-box * {
    color: #0f172a !important;
}
.def-box   { background:#dbeafe; border-left:6px solid #3b82f6; }
.thm-box   { background:#d1fae5; border-left:6px solid #10b981; }
.key-box   { background:#fef9c3; border-left:6px solid #f59e0b; }
.ex-box    { background:#fce7f3; border-left:6px solid #ec4899; }
.warn-box  { background:#fee2e2; border-left:6px solid #ef4444; }
.tip-box   { background:#ede9fe; border-left:6px solid #8b5cf6; }
.formula-box { background:#f0fdf4; border-left:6px solid #22c55e; font-family: monospace; }
.section-header {
    font-size: 1.5rem; font-weight: 700; color: #1e3a8a;
    border-bottom: 3px solid #3b82f6; padding-bottom: 6px; margin-top: 24px;
}
.badge {
    display: inline-block; padding: 3px 10px; border-radius: 12px;
    font-size: 0.78rem; font-weight: 600; margin: 2px;
}
.badge-blue  { background:#dbeafe; color:#1d4ed8; }
.badge-green { background:#d1fae5; color:#065f46; }
.badge-pink  { background:#fce7f3; color:#9d174d; }
</style>
""", unsafe_allow_html=True)

# ─── SIDEBAR NAVIGATION ──────────────────────────────────────────────────────
with st.sidebar:
    st.image("https://www.vt.edu/content/vt_edu/en/communications/brand-guidelines/logos/_jcr_content/article-body/image-20201110T212116.img.512.high.jpg/1604957440020.jpg", width=140)
    st.markdown("## 📊 ISE 5034 Study Hub")
    st.markdown("*Mathematical Probability & Statistics*")
    st.markdown("---")
    page = st.radio("📖 Go to Chapter", [
        "🏠 Home",
        "📐 Ch1: Probability Basics",
        "🎲 Ch2: Random Variables",
        "🔄 Ch3: Transformations & Distributions",
        "🔍 Ch4: Statistical Inference",
        "⚖️ Ch5: Hypothesis Testing",
        "📈 Ch6: Linear Regression",
        "🧪 Practice Quiz"
    ])
    st.markdown("---")
    st.markdown("**Quick Facts**")
    st.info("💡 Hover over charts for details!\nSliders let you explore concepts.")

# ══════════════════════════════════════════════════════════════════════════════
# HOME PAGE
# ══════════════════════════════════════════════════════════════════════════════
if page == "🏠 Home":
    st.title("📊 ISE 5034 — Mathematical Probability & Statistics")
    st.markdown("#### *Your interactive study companion — Virginia Tech*")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='def-box'>
        <b>📚 What is this app?</b><br>
        This is your personal tutor for ISE 5034. Every concept is explained
        in <b>plain English first</b>, then with math, then with an example.
        No concept left behind!
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='thm-box'>
        <b>🎯 How to use it?</b><br>
        Pick a chapter from the sidebar. Each chapter has <b>interactive
        visualizations</b> — move sliders, change parameters, and watch the
        math come alive in real time.
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='key-box'>
        <b>🧠 Color Legend</b><br>
        🔵 <b>Blue</b> = Definition<br>
        🟢 <b>Green</b> = Theorem / Proof<br>
        🟡 <b>Yellow</b> = Key Idea<br>
        🩷 <b>Pink</b> = Example<br>
        🟣 <b>Purple</b> = Tip / Trick
        </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("## 🗺️ Course Roadmap")

    roadmap_data = {
        "Chapter": ["Ch1", "Ch2", "Ch3", "Ch4", "Ch5", "Ch6"],
        "Topic": ["Probability Basics", "Random Variables",
                  "Transformations & Distributions",
                  "Statistical Inference",
                  "Hypothesis Testing", "Linear Regression"],
        "Key Concepts": [
            "Sets, Events, Axioms, Bayes",
            "PMF, PDF, CDF, E[X], Var(X), MGF",
            "Bernoulli→Binomial→Poisson, Normal, Gamma",
            "Estimators, MLE, MOM, Confidence Intervals",
            "H0/H1, p-value, t-test, z-test, χ²-test",
            "Simple & Multiple Regression, OLS"
        ],
        "Difficulty": [1, 2, 3, 3, 4, 4]
    }
    df_road = pd.DataFrame(roadmap_data)

    fig = go.Figure()
    colors = ["#3b82f6","#10b981","#f59e0b","#ec4899","#8b5cf6","#ef4444"]
    for i, row in df_road.iterrows():
        fig.add_trace(go.Bar(
            x=[row["Chapter"]], y=[row["Difficulty"]],
            name=row["Topic"],
            marker_color=colors[i],
            text=row["Topic"], textposition="outside",
            hovertemplate=f"<b>{row['Topic']}</b><br>{row['Key Concepts']}<extra></extra>"
        ))
    fig.update_layout(
        title="Course Difficulty Progression",
        yaxis_title="Complexity (1=Intro, 4=Advanced)",
        showlegend=False, height=350,
        plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")
    st.markdown("## 🔍 Topic Finder")
    topics = {
        "Sample Space": "Ch1 → Probability Basics → Sets & Events",
        "Conditional Probability": "Ch1 → Probability Basics → Conditional Probability",
        "Bayes' Theorem": "Ch1 → Probability Basics → Bayes' Theorem",
        "PMF": "Ch2 → Random Variables → Discrete RVs",
        "PDF": "Ch2 → Random Variables → Continuous RVs",
        "CDF": "Ch2 → Random Variables → CDF",
        "Expected Value": "Ch2 → Random Variables → Expectation",
        "Variance": "Ch2 → Random Variables → Variance",
        "MGF": "Ch2 → Random Variables → MGF",
        "Binomial Distribution": "Ch3 → Distributions → Bernoulli/Binomial",
        "Poisson Distribution": "Ch3 → Distributions → Poisson",
        "Normal Distribution": "Ch3 → Distributions → Normal",
        "Exponential Distribution": "Ch3 → Distributions → Exponential",
        "MLE": "Ch4 → Statistical Inference → Maximum Likelihood",
        "Method of Moments": "Ch4 → Statistical Inference → MOM",
        "Confidence Interval": "Ch4 → Statistical Inference → CI",
        "Hypothesis Testing": "Ch5 → Hypothesis Testing → Framework",
        "p-value": "Ch5 → Hypothesis Testing → p-value",
        "t-test": "Ch5 → Hypothesis Testing → t-test",
        "Chi-squared test": "Ch5 → Hypothesis Testing → Chi-squared",
        "Linear Regression": "Ch6 → Regression → Simple Linear",
        "OLS": "Ch6 → Regression → Least Squares",
        "Unbiasedness": "Ch4 → Statistical Inference → Estimator Properties",
        "MSE": "Ch4 → Statistical Inference → Estimator Properties"
    }
    search = st.text_input("🔎 Search for any concept:", placeholder="e.g., Bayes, MLE, p-value ...")
    if search:
        results = {k: v for k, v in topics.items() if search.lower() in k.lower()}
        if results:
            for k, v in results.items():
                st.success(f"**{k}** → `{v}`")
        else:
            st.warning("No exact match. Try a shorter keyword.")


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 1: PROBABILITY BASICS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📐 Ch1: Probability Basics":
    st.title("📐 Chapter 1: Probability Basics")
    st.markdown("*Think of probability as answering: How likely is something to happen?*")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🌐 Sets & Events", "📏 Axioms", "🔗 Conditional Prob",
        "🧮 Bayes' Theorem", "💡 Interactive"
    ])

    # ── TAB 1: Sets & Events ──────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">Sets & Events: The Language of Probability</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Sample Space (Ω)</b><br>
        The <b>sample space</b> is simply the list of ALL possible outcomes of an experiment.
        Think of it as "everything that could possibly happen."<br><br>
        <b>Example:</b> Flipping two coins → Ω = {HH, HT, TH, TT}
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Event</b><br>
        An <b>event</b> is any <i>subset</i> of the sample space — any collection of outcomes you care about.<br><br>
        <b>Example:</b> "At least one Head" = {HH, HT, TH} ⊆ Ω
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Set Operations</b><br>
            • <b>Union</b> A ∪ B: A <i>or</i> B (either one happens)<br>
            • <b>Intersection</b> A ∩ B: A <i>and</i> B (both happen)<br>
            • <b>Complement</b> Aᶜ: A does <i>not</i> happen<br>
            • <b>De Morgan's Law:</b> (A∪B)ᶜ = Aᶜ ∩ Bᶜ<br>
            &nbsp;&nbsp;Negating a union flips to intersection!
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 Inclusion-Exclusion Principle</b><br>
            When counting, don't double-count the overlap!<br><br>
            P(A ∪ B) = P(A) + P(B) − P(A ∩ B)<br><br>
            For 3 events: subtract pairs, add back triple overlap<br>
            P(A∪B∪C) = P(A)+P(B)+P(C) − P(A∩B) − P(A∩C) − P(B∩C) + P(A∩B∩C)
            </div>""", unsafe_allow_html=True)

        # Venn diagram visualization
        st.markdown("#### 🎨 Interactive Venn Diagram")
        col_a, col_b = st.columns([1, 2])
        with col_a:
            pa = st.slider("P(A)", 0.1, 0.8, 0.4, 0.05)
            pb = st.slider("P(B)", 0.1, 0.8, 0.35, 0.05)
            pab = st.slider("P(A∩B)", 0.0, min(pa, pb), 0.1, 0.05)
        with col_b:
            p_union = pa + pb - pab
            p_aonly = pa - pab
            p_bonly = pb - pab
            fig = go.Figure()
            theta = np.linspace(0, 2*np.pi, 200)
            cx1, cy1, r1 = -0.3, 0, 0.55
            cx2, cy2, r2 =  0.3, 0, 0.50
            fig.add_shape(type="circle", xref="x", yref="y",
                x0=cx1-r1, y0=cy1-r1, x1=cx1+r1, y1=cy1+r1,
                line_color="steelblue", fillcolor="rgba(59,130,246,0.3)", line_width=2)
            fig.add_shape(type="circle", xref="x", yref="y",
                x0=cx2-r2, y0=cy2-r2, x1=cx2+r2, y1=cy2+r2,
                line_color="tomato", fillcolor="rgba(239,68,68,0.3)", line_width=2)
            fig.add_annotation(x=cx1-0.25, y=0.1, text=f"<b>A only</b><br>{p_aonly:.2f}", showarrow=False, font_size=11)
            fig.add_annotation(x=cx2+0.25, y=0.1, text=f"<b>B only</b><br>{p_bonly:.2f}", showarrow=False, font_size=11)
            fig.add_annotation(x=0, y=0, text=f"<b>A∩B</b><br>{pab:.2f}", showarrow=False, font_size=11)
            fig.add_annotation(x=0, y=-0.85, text=f"P(A∪B) = {p_union:.2f}", showarrow=False, font_size=13, font_color="darkgreen")
            fig.update_layout(height=300, xaxis_range=[-1.2, 1.2], yaxis_range=[-1.1, 1.0],
                xaxis_visible=False, yaxis_visible=False, margin=dict(t=20,b=20,l=10,r=10),
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 2: Axioms ─────────────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">Kolmogorov\'s Axioms of Probability</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Big Picture</b><br>
        Kolmogorov gave us 3 simple rules that <i>define</i> what probability must be.
        Every formula in probability follows from these 3 rules.
        </div>""", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>Axiom 1: Non-Negativity</b><br>
            P(A) ≥ 0 for all events A<br><br>
            <i>Translation:</i> Probability can never be negative. You can't have a −20% chance of rain!
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>Axiom 2: Normalization</b><br>
            P(Ω) = 1<br><br>
            <i>Translation:</i> Something must happen. The probability of "any outcome at all" is 100%.
            </div>""", unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class='def-box'>
            <b>Axiom 3: Countable Additivity</b><br>
            If A₁, A₂, ... are disjoint:<br>
            P(A₁ ∪ A₂ ∪ ...) = ΣP(Aᵢ)<br><br>
            <i>Translation:</i> For non-overlapping events, you can just add probabilities.
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 Derived Properties (things that FOLLOW from the axioms)</b><br>
        • P(Aᶜ) = 1 − P(A) &nbsp;&nbsp; → "The probability of NOT-A is 1 minus P(A)"<br>
        • P(∅) = 0 &nbsp;&nbsp; → "Impossible event has probability 0"<br>
        • If A ⊆ B, then P(A) ≤ P(B) &nbsp;&nbsp; → "Bigger set, bigger (or equal) probability"<br>
        • Union Bound: P(A∪B) ≤ P(A) + P(B)
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example: Dice Roll</b><br>
        Roll a fair 6-sided die. Ω = {1, 2, 3, 4, 5, 6}<br>
        Each outcome has P = 1/6<br><br>
        Check: P(Ω) = 6 × (1/6) = 1 ✓ (Axiom 2)<br>
        P(even) = P({2,4,6}) = 3/6 = 1/2<br>
        P(odd) = 1 − P(even) = 1/2 ✓ (Complement rule)
        </div>""", unsafe_allow_html=True)

    # ── TAB 3: Conditional Probability ────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">Conditional Probability</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Definition</b><br>
        P(A | B) = P(A ∩ B) / P(B) &nbsp;&nbsp; (when P(B) > 0)<br><br>
        <b>Plain English:</b> "Given that B already happened, what is the probability that A also happens?"<br>
        When B occurs, our universe SHRINKS from Ω to just B. Then we look for A within that shrunk universe.
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 Multiplication Rule</b><br>
        P(A ∩ B) = P(A|B) · P(B) = P(B|A) · P(A)<br><br>
        Useful for "what's the chance of BOTH A and B happening?"
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 Law of Total Probability</b><br>
        If B₁, B₂, ..., Bₖ form a <b>partition</b> of Ω (mutually exclusive + exhaustive):<br>
        P(A) = Σᵢ P(A | Bᵢ) · P(Bᵢ)<br><br>
        <b>Intuition:</b> Break A into pieces by which "scenario" (Bᵢ) you're in, then add up.
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example: Two Kings from a Deck</b><br>
        Draw 2 cards without replacement. What is P(both Kings)?<br><br>
        Let K₁ = first card is King, K₂ = second card is King<br>
        P(K₁) = 4/52 (4 Kings out of 52 cards)<br>
        P(K₂ | K₁) = 3/51 (only 3 Kings left in 51 remaining cards)<br>
        P(K₁ ∩ K₂) = P(K₂|K₁) · P(K₁) = (3/51) × (4/52) ≈ 0.0045
        </div>""", unsafe_allow_html=True)

        # Conditional probability viz
        st.markdown("#### 🎮 Conditional Probability Explorer")
        col1, col2 = st.columns([1, 2])
        with col1:
            n_total = st.slider("Total population", 50, 500, 200)
            n_disease = st.slider("People with disease", 1, n_total//2, 10)
            sensitivity = st.slider("Test sensitivity (P(+|disease))", 0.5, 1.0, 0.95)
            false_pos = st.slider("False positive rate (P(+|no disease))", 0.0, 0.2, 0.01)
        with col2:
            n_healthy = n_total - n_disease
            true_pos = n_disease * sensitivity
            false_neg = n_disease * (1 - sensitivity)
            false_pos_count = n_healthy * false_pos
            true_neg = n_healthy * (1 - false_pos)
            total_pos = true_pos + false_pos_count
            ppv = true_pos / total_pos if total_pos > 0 else 0
            prev = n_disease / n_total

            labels = ["True Positive", "False Negative", "False Positive", "True Negative"]
            values = [true_pos, false_neg, false_pos_count, true_neg]
            colors_conf = ["#10b981", "#f59e0b", "#ef4444", "#3b82f6"]
            fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=0.4,
                marker_colors=colors_conf)])
            fig.update_layout(height=300, margin=dict(t=30,b=10),
                title=f"Prevalence={prev:.1%} → PPV={ppv:.1%}",
                paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)
            st.markdown(f"""
            <div class='key-box'>
            <b>Key Result:</b><br>
            P(disease | positive test) = {ppv:.3f} = {ppv:.1%}<br>
            <i>Even with {sensitivity:.0%} sensitivity, PPV can be low when disease is rare!</i>
            </div>""", unsafe_allow_html=True)

    # ── TAB 4: Bayes' Theorem ─────────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="section-header">Bayes\' Theorem</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Bayes' Theorem</b><br>
        P(Bᵢ | A) = [P(A | Bᵢ) · P(Bᵢ)] / Σⱼ[P(A | Bⱼ) · P(Bⱼ)]<br><br>
        <b>Plain English:</b> "I had a belief (prior). I saw evidence. How should I update my belief (posterior)?"<br>
        Posterior ∝ Likelihood × Prior
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Three Components</b><br>
        • <b>Prior P(Bᵢ)</b> — what you believed BEFORE seeing data<br>
        • <b>Likelihood P(A|Bᵢ)</b> — how probable is the evidence given each hypothesis<br>
        • <b>Posterior P(Bᵢ|A)</b> — your updated belief AFTER seeing evidence
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Famous Example: HIV Testing</b><br>
        Given: Sensitivity = 95%, False positive rate = 1%, Prevalence = 0.36%<br><br>
        Let D = "has HIV", E = "tests positive"<br>
        P(D) = 0.0036, P(E|D) = 0.95, P(E|Dᶜ) = 0.01<br><br>
        P(D|E) = (0.95 × 0.0036) / [(0.95 × 0.0036) + (0.01 × 0.9964)] ≈ <b>0.256</b><br><br>
        Surprising! Even with 95% sensitivity, only ~26% of positive tests are truly positive.
        Why? Because the disease is VERY rare (0.36% prevalence).
        </div>""", unsafe_allow_html=True)

        # Bayes interactive calculator
        st.markdown("#### 🧮 Bayes' Theorem Calculator")
        col1, col2 = st.columns(2)
        with col1:
            prior = st.slider("Prior P(Disease)", 0.001, 0.5, 0.0036, 0.001, format="%.3f")
            sens = st.slider("Sensitivity P(+|Disease)", 0.5, 1.0, 0.95, 0.01)
            fpr = st.slider("False Positive Rate P(+|No Disease)", 0.0, 0.3, 0.01, 0.005)

        with col2:
            ppos = sens * prior + fpr * (1 - prior)
            ppv_bayes = (sens * prior) / ppos if ppos > 0 else 0
            npv = ((1-sens)*prior + (1-fpr)*(1-prior))
            ppv_neg = ((1-sens)*prior) / npv if npv > 0 else 0

            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=ppv_bayes * 100,
                title={'text': "P(Disease | Positive Test) %"},
                gauge={
                    'axis': {'range': [0, 100]},
                    'bar': {'color': "#3b82f6"},
                    'steps': [
                        {'range': [0, 30], 'color': "#fee2e2"},
                        {'range': [30, 70], 'color': "#fef9c3"},
                        {'range': [70, 100], 'color': "#d1fae5"}
                    ]
                }
            ))
            fig.update_layout(height=280, margin=dict(t=20,b=10),
                              paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

        st.markdown(f"""
        <div class='key-box'>
        P(Disease | Positive) = <b>{ppv_bayes:.4f}</b> ({ppv_bayes:.1%})<br>
        P(Disease | Negative) = <b>{ppv_neg:.6f}</b> ({ppv_neg:.4%})
        </div>""", unsafe_allow_html=True)

    # ── TAB 5: Interactive ────────────────────────────────────────────────────
    with tab5:
        st.markdown('<div class="section-header">🎮 Probability Simulator</div>', unsafe_allow_html=True)
        st.markdown("**Roll multiple dice and see probability in action!**")

        col1, col2 = st.columns([1, 2])
        with col1:
            n_dice = st.slider("Number of dice", 1, 5, 2)
            n_sides = st.slider("Sides per die", 4, 20, 6)
            n_simulations = st.slider("Number of rolls", 100, 10000, 1000)
            if st.button("🎲 Roll!"):
                results = np.sum(np.random.randint(1, n_sides+1, size=(n_simulations, n_dice)), axis=1)
                st.session_state['dice_results'] = results
                st.session_state['dice_params'] = (n_dice, n_sides)

        with col2:
            if 'dice_results' in st.session_state:
                results = st.session_state['dice_results']
                nd, ns = st.session_state['dice_params']
                counts = np.bincount(results, minlength=nd*ns+1)[nd:]
                x_vals = list(range(nd, nd*ns+1))
                empirical = counts / n_simulations
                theoretical = []
                for s in x_vals:
                    p = 0
                    for combo in np.ndindex(*([ns]*nd)):
                        if sum(c+1 for c in combo) == s:
                            p += 1
                    theoretical.append(p / ns**nd)

                fig = go.Figure()
                fig.add_trace(go.Bar(x=x_vals, y=empirical, name="Simulated",
                    marker_color="rgba(59,130,246,0.7)"))
                fig.add_trace(go.Scatter(x=x_vals, y=theoretical, name="Theoretical",
                    mode="lines+markers", line=dict(color="red", width=2)))
                fig.update_layout(height=320, title=f"Sum of {nd} d{ns} dice",
                    xaxis_title="Sum", yaxis_title="Probability",
                    plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("👆 Set parameters and click Roll! to simulate")


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 2: RANDOM VARIABLES
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🎲 Ch2: Random Variables":
    st.title("🎲 Chapter 2: Random Variables")
    st.markdown("*A Random Variable turns outcomes into numbers so we can do math with them.*")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🔤 RV Basics", "📊 PMF & PDF", "📈 CDF", "⚖️ E[X] & Var(X)", "🔑 MGF"
    ])

    # ── TAB 1: RV Basics ──────────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">From Outcomes to Numbers</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Random Variable</b><br>
        A random variable (RV) X is a <b>function</b> that maps each outcome ω in the sample space Ω
        to a real number: X: Ω → ℝ<br><br>
        <b>Simple analogy:</b> Flip 2 coins. Instead of tracking "HH, HT, TH, TT",
        define X = number of Heads. Now X(HH)=2, X(HT)=1, X(TH)=1, X(TT)=0.
        We converted letter outcomes into numbers!
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Discrete RV</b><br>
            Takes a countable set of values<br>
            (can be listed: 0, 1, 2, 3, ...)<br><br>
            Examples: number of heads, number of defects, count of customers
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Continuous RV</b><br>
            Takes any value in an interval<br>
            (uncountably many values)<br><br>
            Examples: height, weight, time until failure, temperature
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Geometric Distribution Example (from class)</b><br>
        Toss a coin with P(Heads) = p until the first Head. Let N = number of flips needed.<br><br>
        P(N=1) = p &nbsp;&nbsp; (got Head on 1st flip)<br>
        P(N=2) = (1−p)p &nbsp;&nbsp; (Tail then Head)<br>
        P(N=n) = (1−p)^(n−1) · p &nbsp;&nbsp; (n−1 Tails, then 1 Head)<br><br>
        Check: Σ P(N=n) = p · 1/(1−(1−p)) = 1 ✓
        </div>""", unsafe_allow_html=True)

    # ── TAB 2: PMF & PDF ──────────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">PMF (Discrete) and PDF (Continuous)</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 PMF — Probability Mass Function</b><br>
            For a discrete RV X:<br>
            pₓ(x) = P(X = x)<br><br>
            Properties:<br>
            • pₓ(x) ≥ 0 for all x<br>
            • Σₓ pₓ(x) = 1<br><br>
            <i>Think of it as a bar chart — each bar height is the probability of that exact value.</i>
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 PDF — Probability Density Function</b><br>
            For a continuous RV X:<br>
            P(a ≤ X ≤ b) = ∫ₐᵇ f(x) dx<br><br>
            Properties:<br>
            • f(x) ≥ 0 for all x<br>
            • ∫₋∞^∞ f(x) dx = 1<br>
            • P(X = any exact value) = 0!<br><br>
            <i>Probability is the AREA under the curve, not the height.</i>
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='warn-box'>
        <b>⚠️ Common Mistake!</b><br>
        For continuous RVs, P(X = 5) = 0. This is not a mistake — it's correct!
        The probability of hitting <i>exactly</i> 5.000000... is zero.
        We can only ask: P(4.9 ≤ X ≤ 5.1) = some positive number.
        </div>""", unsafe_allow_html=True)

        # PMF visualization: Sum of two dice
        st.markdown("#### 🎲 PMF Example: Sum of Two Fair Dice")
        pmf_x = list(range(2, 13))
        pmf_y = [(6 - abs(7-x))/36 for x in pmf_x]
        fig = go.Figure(go.Bar(x=pmf_x, y=pmf_y, marker_color="#3b82f6",
            text=[f"{y:.3f}" for y in pmf_y], textposition="outside"))
        fig.update_layout(height=300, xaxis_title="Sum of Two Dice",
            yaxis_title="P(X = x)", plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    # ── TAB 3: CDF ────────────────────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">CDF — Cumulative Distribution Function</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 CDF</b><br>
        F_X(x) = P(X ≤ x)<br><br>
        <b>Plain English:</b> The CDF tells you "what fraction of the time is X at most x?"<br>
        It always starts at 0 (for very small x) and ends at 1 (for very large x).<br><br>
        Key property: P(a < X ≤ b) = F(b) − F(a)
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Discrete CDF</b><br>
            Looks like a <b>staircase</b> — it jumps up at each possible value by the probability of that value.
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Continuous CDF</b><br>
            A smooth, S-shaped curve that goes from 0 to 1.
            The PDF is the <b>derivative</b> of the CDF: f(x) = F'(x)
            </div>""", unsafe_allow_html=True)

        # CDF visualization
        rv_type = st.selectbox("Choose distribution to visualize:", ["Normal", "Exponential", "Uniform"])
        x_range = np.linspace(-4, 10, 400)

        if rv_type == "Normal":
            mu = st.slider("Mean (μ)", -3.0, 3.0, 0.0)
            sigma = st.slider("Std Dev (σ)", 0.1, 3.0, 1.0)
            pdf_vals = stats.norm.pdf(x_range, mu, sigma)
            cdf_vals = stats.norm.cdf(x_range, mu, sigma)
            x_range_plot = x_range
        elif rv_type == "Exponential":
            lam = st.slider("Rate (λ)", 0.1, 3.0, 1.0)
            x_range_plot = np.linspace(0, 8, 400)
            pdf_vals = stats.expon.pdf(x_range_plot, scale=1/lam)
            cdf_vals = stats.expon.cdf(x_range_plot, scale=1/lam)
        else:
            a = st.slider("Lower bound (a)", -3.0, 0.0, 0.0)
            b = st.slider("Upper bound (b)", 0.1, 5.0, 1.0)
            x_range_plot = np.linspace(a-1, b+1, 400)
            pdf_vals = stats.uniform.pdf(x_range_plot, a, b-a)
            cdf_vals = stats.uniform.cdf(x_range_plot, a, b-a)

        fig = make_subplots(rows=1, cols=2, subplot_titles=["PDF/PMF", "CDF"])
        fig.add_trace(go.Scatter(x=x_range_plot, y=pdf_vals, fill="tozeroy",
            fillcolor="rgba(59,130,246,0.3)", line=dict(color="#3b82f6", width=2),
            name="PDF"), row=1, col=1)
        fig.add_trace(go.Scatter(x=x_range_plot, y=cdf_vals,
            line=dict(color="#10b981", width=2), name="CDF"), row=1, col=2)
        fig.update_layout(height=320, showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    # ── TAB 4: Expectation and Variance ───────────────────────────────────────
    with tab4:
        st.markdown('<div class="section-header">Expected Value & Variance</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Expected Value E[X]</b><br>
            The long-run average. The "center of mass" of the distribution.<br><br>
            • Discrete: E[X] = Σ x · P(X=x)<br>
            • Continuous: E[X] = ∫ x · f(x) dx<br><br>
            <b>Linearity of Expectation (always true!):</b><br>
            E[aX + b] = a·E[X] + b<br>
            E[X + Y] = E[X] + E[Y]
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Variance Var(X)</b><br>
            How spread out is the distribution?<br><br>
            Var(X) = E[(X − μ)²] = E[X²] − (E[X])²<br><br>
            <b>Key property:</b><br>
            Var(aX + b) = a² · Var(X)<br>
            (Adding a constant doesn't change spread, but scaling does — SQUARED!)
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='warn-box'>
        <b>⚠️ Variance is NOT Linear!</b><br>
        Var(X + Y) ≠ Var(X) + Var(Y) in general!<br>
        Var(X + Y) = Var(X) + Var(Y) + 2·Cov(X,Y)<br><br>
        Only if X and Y are <b>independent</b>: Cov(X,Y)=0, so Var(X+Y) = Var(X) + Var(Y).
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example from Class</b><br>
        f(x) = 4x³ for 0 < x < 1<br><br>
        E[X] = ∫₀¹ x · 4x³ dx = ∫₀¹ 4x⁴ dx = [4x⁵/5]₀¹ = 4/5<br>
        E[X²] = ∫₀¹ x² · 4x³ dx = [4x⁶/6]₀¹ = 2/3<br>
        Var(X) = E[X²] − (E[X])² = 2/3 − (4/5)² = 2/3 − 16/25 = 2/75
        </div>""", unsafe_allow_html=True)

        # Interactive E[X] and Var(X) visualization
        st.markdown("#### 🎮 Distribution Explorer")
        dist_choice = st.selectbox("Distribution:", ["Normal", "Exponential", "Uniform", "Chi-squared"])
        c1, c2 = st.columns([1, 2])
        with c1:
            if dist_choice == "Normal":
                mu_v = st.slider("μ", -3.0, 3.0, 0.0)
                sig_v = st.slider("σ", 0.1, 3.0, 1.0)
                dist_obj = stats.norm(mu_v, sig_v)
                true_mean, true_var = mu_v, sig_v**2
                x_vals = np.linspace(mu_v - 4*sig_v, mu_v + 4*sig_v, 300)
            elif dist_choice == "Exponential":
                lam_v = st.slider("λ (rate)", 0.1, 3.0, 1.0)
                dist_obj = stats.expon(scale=1/lam_v)
                true_mean, true_var = 1/lam_v, 1/lam_v**2
                x_vals = np.linspace(0, 5/lam_v, 300)
            elif dist_choice == "Uniform":
                a_v = st.slider("a (lower)", -2.0, 0.0, 0.0)
                b_v = st.slider("b (upper)", 0.1, 4.0, 1.0)
                dist_obj = stats.uniform(a_v, b_v - a_v)
                true_mean, true_var = (a_v+b_v)/2, (b_v-a_v)**2/12
                x_vals = np.linspace(a_v-0.5, b_v+0.5, 300)
            else:
                df_chi = st.slider("Degrees of freedom", 1, 20, 5)
                dist_obj = stats.chi2(df_chi)
                true_mean, true_var = df_chi, 2*df_chi
                x_vals = np.linspace(0, df_chi + 4*np.sqrt(2*df_chi), 300)

            st.markdown(f"""
            <div class='thm-box'>
            <b>Computed Values</b><br>
            E[X] = {true_mean:.4f}<br>
            Var(X) = {true_var:.4f}<br>
            Std Dev = {np.sqrt(true_var):.4f}
            </div>""", unsafe_allow_html=True)
        with c2:
            y_vals = dist_obj.pdf(x_vals)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_vals, y=y_vals, fill="tozeroy",
                fillcolor="rgba(59,130,246,0.3)", line=dict(color="#3b82f6"), name="PDF"))
            fig.add_vline(x=true_mean, line_dash="dash", line_color="red",
                annotation_text=f"E[X]={true_mean:.2f}", annotation_position="top right")
            low_1sig = true_mean - np.sqrt(true_var)
            hi_1sig = true_mean + np.sqrt(true_var)
            mask = (x_vals >= low_1sig) & (x_vals <= hi_1sig)
            fig.add_trace(go.Scatter(x=x_vals[mask], y=y_vals[mask], fill="tozeroy",
                fillcolor="rgba(239,68,68,0.3)", line=dict(color="red", width=0),
                name="±1σ region"))
            fig.update_layout(height=330, xaxis_title="x", yaxis_title="f(x)",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 5: MGF ────────────────────────────────────────────────────────────
    with tab5:
        st.markdown('<div class="section-header">Moment Generating Functions (MGF)</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 MGF Definition</b><br>
        φ_X(t) = E[e^{tX}] (provided this expectation exists near t=0)<br><br>
        <b>Why is it useful?</b><br>
        The MGF is like a "fingerprint" of a distribution. Two different distributions can't
        have the same MGF. Plus, it gives you ALL moments at once!
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 The Magic Derivatives</b><br>
        E[X] = φ'(0) &nbsp;&nbsp; (1st derivative at t=0)<br>
        E[X²] = φ''(0) &nbsp;&nbsp; (2nd derivative at t=0)<br>
        E[Xⁿ] = φ⁽ⁿ⁾(0) &nbsp;&nbsp; (n-th derivative at t=0)<br><br>
        Var(X) = φ''(0) − [φ'(0)]²<br><br>
        <b>Key property for sums:</b> If X, Y are independent:<br>
        φ_{X+Y}(t) = φ_X(t) · φ_Y(t)
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example: Exponential RV</b><br>
        f(x) = λe^{-λx} for x ≥ 0<br><br>
        MGF: φ(t) = λ/(λ−t) for t < λ<br><br>
        φ'(t) = λ/(λ−t)² &nbsp;&nbsp;→&nbsp;&nbsp; E[X] = φ'(0) = 1/λ ✓<br>
        φ''(t) = 2λ/(λ−t)³ &nbsp;&nbsp;→&nbsp;&nbsp; E[X²] = φ''(0) = 2/λ²<br>
        Var(X) = 2/λ² − (1/λ)² = 1/λ² ✓
        </div>""", unsafe_allow_html=True)

        mgf_data = {
            "Distribution": ["Bernoulli(p)", "Binomial(n,p)", "Geometric(p)", "Poisson(λ)", "Normal(μ,σ²)", "Exponential(λ)"],
            "MGF φ(t)": ["1-p+pe^t", "(1-p+pe^t)ⁿ", "pe^t/(1-(1-p)e^t)", "exp(λ(e^t-1))", "exp(μt + σ²t²/2)", "λ/(λ-t)"],
            "E[X]": ["p", "np", "1/p", "λ", "μ", "1/λ"],
            "Var(X)": ["p(1-p)", "np(1-p)", "(1-p)/p²", "λ", "σ²", "1/λ²"]
        }
        st.dataframe(pd.DataFrame(mgf_data), use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 3: TRANSFORMATIONS & DISTRIBUTIONS
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔄 Ch3: Transformations & Distributions":
    st.title("🔄 Chapter 3: Common Distributions")
    st.markdown("*A tour of the most important probability distributions in engineering*")

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🎯 Bernoulli Family", "⚡ Poisson Family", "🔔 Normal", "🔧 CDF/Jacobian Method", "📊 Explorer"
    ])

    # ── TAB 1: Bernoulli Family ───────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">The Bernoulli Family of Distributions</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Big Idea</b><br>
        All of these distributions come from the same experiment: a "Bernoulli trial" — something
        that either succeeds (probability p) or fails (probability 1−p). They just answer different questions.
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Bernoulli(p)</b><br>
            Single trial. X = 1 (success) or X = 0 (failure)<br>
            E[X] = p &nbsp;&nbsp; Var(X) = p(1−p)
            </div>""", unsafe_allow_html=True)
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Binomial(n, p)</b><br>
            n independent trials. X = number of successes<br>
            P(X=k) = C(n,k) pᵏ (1−p)^{n−k}<br>
            E[X] = np &nbsp;&nbsp; Var(X) = np(1−p)
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Geometric(p)</b><br>
            Keep trying until first success. X = number of trials needed<br>
            P(X=k) = (1−p)^{k−1} p<br>
            E[X] = 1/p &nbsp;&nbsp; Var(X) = (1−p)/p²
            </div>""", unsafe_allow_html=True)
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Negative Binomial(r, p)</b><br>
            Keep going until r-th success. X = total trials needed<br>
            P(X=n) = C(n−1, r−1) pʳ (1−p)^{n−r}<br>
            E[X] = r/p &nbsp;&nbsp; Var(X) = r(1−p)/p²
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Hospital Overbooking Example (from class)</b><br>
        Hospital capacity = 20 beds. 12% of patients don't show up. If hospital books B=22 patients:<br><br>
        X = # who show up ~ Binomial(22, 0.88)<br>
        P(X > 20 | B=22) = P(X=21) + P(X=22)<br>
        = C(22,21)×0.88²¹×0.12 + C(22,22)×0.88²² = 0.209<br><br>
        About a 21% chance of being overbooked when booking 22 patients!
        </div>""", unsafe_allow_html=True)

        # Interactive Binomial
        st.markdown("#### 🎮 Binomial Distribution Explorer")
        col1, col2 = st.columns([1, 2])
        with col1:
            n_bin = st.slider("n (trials)", 1, 50, 10)
            p_bin = st.slider("p (success probability)", 0.01, 0.99, 0.5)
            show_cdf = st.checkbox("Also show CDF")
        with col2:
            x_binom = list(range(n_bin + 1))
            pmf_binom = [stats.binom.pmf(k, n_bin, p_bin) for k in x_binom]
            cdf_binom = [stats.binom.cdf(k, n_bin, p_bin) for k in x_binom]
            fig = go.Figure()
            fig.add_trace(go.Bar(x=x_binom, y=pmf_binom, name="PMF",
                marker_color="#3b82f6", text=[f"{v:.3f}" for v in pmf_binom]))
            if show_cdf:
                fig.add_trace(go.Scatter(x=x_binom, y=cdf_binom, name="CDF",
                    mode="lines+markers", line=dict(color="red", width=2),
                    yaxis="y2"))
                fig.update_layout(yaxis2=dict(overlaying="y", side="right", title="CDF"))
            fig.update_layout(height=320, xaxis_title="k", yaxis_title="P(X=k)",
                title=f"Binomial(n={n_bin}, p={p_bin}) | E[X]={n_bin*p_bin:.2f}, Var(X)={n_bin*p_bin*(1-p_bin):.2f}",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 2: Poisson Family ─────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">The Poisson Family: Counting Events Over Time</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Poisson Process Big Picture</b><br>
        Imagine events happening at random over time — customers arriving, earthquakes, phone calls.
        Three distributions describe this situation from different angles.
        </div>""", unsafe_allow_html=True)

        col1, col2, col3 = st.columns(3)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Poisson(λ)</b><br>
            <i>How many events in time interval t?</i><br><br>
            P(X=k) = e^{-λ} λᵏ / k!<br>
            E[X] = λ &nbsp;&nbsp; Var(X) = λ<br><br>
            Mean = Variance (unique property!)
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Exponential(λ)</b><br>
            <i>How long until the FIRST event?</i><br><br>
            f(x) = λe^{-λx} for x ≥ 0<br>
            E[X] = 1/λ &nbsp;&nbsp; Var(X) = 1/λ²<br><br>
            Only continuous memoryless distribution!
            </div>""", unsafe_allow_html=True)
        with col3:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Gamma(α, λ)</b><br>
            <i>How long until the α-th event?</i><br><br>
            f(x) = λe^{-λx}(λx)^{α−1}/Γ(α)<br>
            E[X] = α/λ &nbsp;&nbsp; Var(X) = α/λ²<br><br>
            Sum of α independent Exp(λ) RVs
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Bank Customers Example (from class)</b><br>
        4 customers arrive per 10 minutes on average. λ = 4.<br>
        P(X ≤ 3) = e⁻⁴(4⁰/0! + 4¹/1! + 4²/2! + 4³/3!)<br>
        = e⁻⁴(1 + 4 + 8 + 10.67) = e⁻⁴ × 23.67 ≈ 0.195<br><br>
        About 19.5% chance of ≤3 customers arriving in a 10-minute window.
        </div>""", unsafe_allow_html=True)

        # Poisson visualization
        st.markdown("#### 🎮 Poisson/Exponential/Gamma Explorer")
        col1, col2 = st.columns([1, 2])
        with col1:
            lam_pois = st.slider("Rate λ", 0.5, 10.0, 3.0, 0.5)
            alpha_gamma = st.slider("Shape α (Gamma)", 1, 10, 3)
            dist_fam = st.radio("Show distribution:", ["Poisson (counts)", "Exponential (wait for 1st)", "Gamma (wait for α-th)"])
        with col2:
            if dist_fam == "Poisson (counts)":
                x_range = range(0, int(lam_pois * 3 + 5))
                y_vals = [stats.poisson.pmf(k, lam_pois) for k in x_range]
                fig = go.Figure(go.Bar(x=list(x_range), y=y_vals, marker_color="#10b981"))
                fig.update_layout(title=f"Poisson(λ={lam_pois}) | E[X]={lam_pois}, Var={lam_pois}",
                    xaxis_title="k (count)", yaxis_title="P(X=k)")
            elif dist_fam == "Exponential (wait for 1st)":
                x_range = np.linspace(0, 5/lam_pois, 300)
                y_vals = stats.expon.pdf(x_range, scale=1/lam_pois)
                fig = go.Figure(go.Scatter(x=x_range, y=y_vals, fill="tozeroy",
                    fillcolor="rgba(16,185,129,0.3)", line=dict(color="#10b981")))
                fig.update_layout(title=f"Exp(λ={lam_pois}) | E[X]={1/lam_pois:.2f}",
                    xaxis_title="wait time", yaxis_title="f(x)")
            else:
                x_range = np.linspace(0, (alpha_gamma + 3*np.sqrt(alpha_gamma))/lam_pois, 300)
                y_vals = stats.gamma.pdf(x_range, alpha_gamma, scale=1/lam_pois)
                fig = go.Figure(go.Scatter(x=x_range, y=y_vals, fill="tozeroy",
                    fillcolor="rgba(16,185,129,0.3)", line=dict(color="#10b981")))
                fig.update_layout(title=f"Gamma(α={alpha_gamma}, λ={lam_pois}) | E[X]={alpha_gamma/lam_pois:.2f}",
                    xaxis_title="wait time", yaxis_title="f(x)")
            fig.update_layout(height=320, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 3: Normal Distribution ────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">The Normal Distribution — The King of Distributions</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 Normal Distribution N(μ, σ²)</b><br>
        f(x) = (1/σ√(2π)) · exp(−(x−μ)²/(2σ²))<br><br>
        <b>Why is it so important?</b><br>
        The Central Limit Theorem says that the average of ANY random variable tends to be Normal
        as the sample size grows. So it shows up EVERYWHERE in statistics!
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Standardization Trick</b><br>
            Any Normal X ~ N(μ, σ²) can be converted to Z ~ N(0,1) by:<br>
            Z = (X − μ) / σ<br><br>
            Then use the standard normal table Φ(z) to find probabilities:<br>
            P(a ≤ X ≤ b) = Φ((b−μ)/σ) − Φ((a−μ)/σ)
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 68-95-99.7 Rule</b><br>
            For X ~ N(μ, σ²):<br>
            • P(μ−σ ≤ X ≤ μ+σ) ≈ 68%<br>
            • P(μ−2σ ≤ X ≤ μ+2σ) ≈ 95%<br>
            • P(μ−3σ ≤ X ≤ μ+3σ) ≈ 99.7%
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example from Class: Male Height</b><br>
        Height ~ N(μ=70, σ=4) inches<br>
        P(67 < X ≤ 71) = Φ((71−70)/4) − Φ((67−70)/4)<br>
        = Φ(0.25) − Φ(−0.75) = 0.5987 − 0.2266 = 0.3721<br><br>
        About 37% of men are between 67 and 71 inches tall.
        </div>""", unsafe_allow_html=True)

        # Normal probability calculator
        st.markdown("#### 🧮 Normal Probability Calculator")
        col1, col2, col3 = st.columns([1, 1, 2])
        with col1:
            mu_norm = st.number_input("μ (mean)", value=70.0)
            sigma_norm = st.number_input("σ (std dev)", value=4.0, min_value=0.01)
        with col2:
            a_norm = st.number_input("Lower bound a", value=67.0)
            b_norm = st.number_input("Upper bound b", value=71.0)
        with col3:
            prob = stats.norm.cdf(b_norm, mu_norm, sigma_norm) - stats.norm.cdf(a_norm, mu_norm, sigma_norm)
            x_plot = np.linspace(mu_norm - 4*sigma_norm, mu_norm + 4*sigma_norm, 400)
            y_plot = stats.norm.pdf(x_plot, mu_norm, sigma_norm)
            mask = (x_plot >= a_norm) & (x_plot <= b_norm)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=x_plot, y=y_plot, line=dict(color="#3b82f6", width=2), name="PDF"))
            fig.add_trace(go.Scatter(x=x_plot[mask], y=y_plot[mask], fill="tozeroy",
                fillcolor="rgba(239,68,68,0.5)", line=dict(width=0),
                name=f"P={prob:.4f}"))
            fig.update_layout(height=280, title=f"P({a_norm:.1f} ≤ X ≤ {b_norm:.1f}) = {prob:.4f}",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 4: Transformations ────────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="section-header">CDF Method & Jacobian for Transformations</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Problem</b><br>
        We know the distribution of X, but we need the distribution of Y = g(X).
        Two methods: CDF Method (general) and Jacobian Method (for continuous, one-to-one g).
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 CDF Method (Step by Step)</b><br>
            1. Start: F_Y(y) = P(Y ≤ y)<br>
            2. Substitute: = P(g(X) ≤ y)<br>
            3. Solve for X: invert the inequality<br>
            4. Differentiate: f_Y(y) = F'_Y(y)<br><br>
            Works for any function g, even if not one-to-one!
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 Jacobian Method (for one-to-one g)</b><br>
            If Y = g(X) is one-to-one with inverse X = h(Y):<br>
            f_Y(y) = f_X(h(y)) · |h'(y)|<br><br>
            The |h'(y)| term is the Jacobian — it accounts for how the transformation stretches/squishes the axis.
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Example: Y = X² where X ~ Uniform(0,1)</b><br><br>
        <b>CDF Method:</b><br>
        F_Y(y) = P(X² ≤ y) = P(X ≤ √y) = F_X(√y) = √y &nbsp; for 0 ≤ y ≤ 1<br>
        f_Y(y) = d/dy [√y] = 1/(2√y) &nbsp; for 0 ≤ y ≤ 1<br><br>
        <b>Check:</b> ∫₀¹ 1/(2√y) dy = [√y]₀¹ = 1 ✓
        </div>""", unsafe_allow_html=True)

        # Transformation visualization
        st.markdown("#### 🎮 Transformation Explorer: Y = Xⁿ where X ~ Uniform(0,1)")
        power = st.slider("Power n (Y = Xⁿ)", 0.5, 5.0, 2.0, 0.5)
        x_unif = np.linspace(0.001, 1, 400)
        y_trans = x_unif ** power
        f_Y = (1/power) * y_trans ** ((1-power)/power)
        fig = make_subplots(rows=1, cols=2, subplot_titles=["X ~ Uniform(0,1)", f"Y = X^{power} distribution"])
        fig.add_trace(go.Scatter(x=x_unif, y=np.ones_like(x_unif), fill="tozeroy",
            fillcolor="rgba(59,130,246,0.3)", line=dict(color="#3b82f6")), row=1, col=1)
        fig.add_trace(go.Scatter(x=y_trans, y=f_Y, fill="tozeroy",
            fillcolor="rgba(239,68,68,0.3)", line=dict(color="red")), row=1, col=2)
        fig.update_layout(height=300, showlegend=False,
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    # ── TAB 5: Distribution Explorer ─────────────────────────────────────────
    with tab5:
        st.markdown('<div class="section-header">📊 Full Distribution Comparison</div>', unsafe_allow_html=True)
        dists_to_compare = st.multiselect("Select distributions to compare:",
            ["Normal(0,1)", "Exponential(1)", "Gamma(3,1)", "Uniform(0,1)", "Beta(2,5)"],
            default=["Normal(0,1)", "Exponential(1)"])
        x_comp = np.linspace(-4, 8, 500)
        fig = go.Figure()
        color_map = {"Normal(0,1)": "#3b82f6", "Exponential(1)": "#10b981",
                     "Gamma(3,1)": "#f59e0b", "Uniform(0,1)": "#ec4899", "Beta(2,5)": "#8b5cf6"}
        for d in dists_to_compare:
            if d == "Normal(0,1)":
                y = stats.norm.pdf(x_comp)
            elif d == "Exponential(1)":
                y = np.where(x_comp >= 0, stats.expon.pdf(x_comp), 0)
            elif d == "Gamma(3,1)":
                y = np.where(x_comp >= 0, stats.gamma.pdf(x_comp, 3), 0)
            elif d == "Uniform(0,1)":
                y = np.where((x_comp >= 0) & (x_comp <= 1), 1.0, 0.0)
            else:
                y = np.where((x_comp >= 0) & (x_comp <= 1), stats.beta.pdf(x_comp, 2, 5), 0)
            fig.add_trace(go.Scatter(x=x_comp, y=y, name=d, line=dict(color=color_map[d], width=2)))
        fig.update_layout(height=380, xaxis_title="x", yaxis_title="PDF f(x)",
            plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 4: STATISTICAL INFERENCE
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🔍 Ch4: Statistical Inference":
    st.title("🔍 Chapter 4: Statistical Inference")
    st.markdown("*We use sample data to learn about unknown population parameters.*")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📌 Point Estimation", "🔬 MLE", "📐 Method of Moments", "📏 Confidence Intervals"
    ])

    # ── TAB 1: Point Estimation ───────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">Point Estimators & Their Properties</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Setup</b><br>
        We have a population with some unknown parameter θ (like a mean or variance).
        We take a sample X₁, X₂, ..., Xₙ and use it to guess θ.
        The function T = T(X₁,...,Xₙ) we use to guess is called an <b>estimator</b>.
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Unbiasedness</b><br>
            An estimator T is unbiased if E[T] = θ<br>
            (On average, it hits the target!)<br><br>
            <b>Example:</b> Sample mean X̄ is unbiased for μ:<br>
            E[X̄] = E[(X₁+...+Xₙ)/n] = nμ/n = μ ✓
            </div>""", unsafe_allow_html=True)
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Variance of Estimator</b><br>
            How spread out are the estimates over repeated samples?<br><br>
            For X̄: Var(X̄) = σ²/n<br>
            (Bigger sample → more precise estimate)
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Mean Squared Error (MSE)</b><br>
            The gold standard for comparing estimators:<br><br>
            MSE(T) = Var(T) + [Bias(T)]²<br><br>
            • Low variance = consistent<br>
            • Low bias = accurate<br>
            • Best estimator: minimizes MSE
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 Bias-Variance Tradeoff Analogy</b><br>
        Think of archery:<br>
        • <b>Unbiased, high variance:</b> Shots scattered around the bullseye — average is correct, but spread out<br>
        • <b>Biased, low variance:</b> Shots clustered tightly but off-center<br>
        • <b>We want both:</b> Shots clustered tightly around the bullseye (low bias AND low variance)
        </div>""", unsafe_allow_html=True)

        # Bias-Variance visualization
        st.markdown("#### 🎯 Bias-Variance Tradeoff Visualization")
        col1, col2 = st.columns(2)
        np.random.seed(42)
        with col1:
            st.markdown("**Low Bias, High Variance**")
            theta_true = st.slider("True θ", 0.0, 10.0, 5.0)
            n_samples = st.slider("Sample size n", 5, 100, 20)

        with col2:
            samples_1 = np.random.normal(theta_true, 3/np.sqrt(n_samples), 200)
            samples_2 = np.random.normal(theta_true + 2, 0.5/np.sqrt(n_samples), 200)

            fig = go.Figure()
            fig.add_trace(go.Histogram(x=samples_1, name="Unbiased (high var)",
                nbinsx=30, marker_color="rgba(59,130,246,0.6)", opacity=0.8))
            fig.add_trace(go.Histogram(x=samples_2, name="Biased (low var)",
                nbinsx=30, marker_color="rgba(239,68,68,0.6)", opacity=0.8))
            fig.add_vline(x=theta_true, line_dash="dash", line_color="black", line_width=2,
                annotation_text=f"True θ={theta_true}")
            fig.update_layout(barmode="overlay", height=300,
                title="Sampling Distributions of Two Estimators",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 2: MLE ────────────────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">Maximum Likelihood Estimation (MLE)</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 The Idea</b><br>
        "Find the parameter value θ that makes the observed data most probable."<br><br>
        Likelihood: L(θ) = Π f(xᵢ; θ) (product of densities at observed data)<br>
        Log-likelihood: ℓ(θ) = Σ log f(xᵢ; θ) (easier to maximize)<br>
        MLE: θ̂ = argmax L(θ) = argmax ℓ(θ)
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 MLE Properties (for large n)</b><br>
        1. <b>Consistent:</b> θ̂ → θ as n → ∞<br>
        2. <b>Asymptotically Normal:</b> √n(θ̂ − θ) → N(0, 1/I(θ)) where I(θ) is Fisher Information<br>
        3. <b>Efficient:</b> Achieves the Cramér-Rao lower bound — no estimator can do better!
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 MLE for Exponential Distribution</b><br>
        f(x; θ) = (1/θ)e^{−x/θ} for x > 0<br><br>
        Log-likelihood: ℓ(θ) = −n log(θ) − (1/θ)Σxᵢ<br>
        Take derivative and set to 0:<br>
        ∂ℓ/∂θ = −n/θ + (1/θ²)Σxᵢ = 0<br><br>
        Solve: θ̂ = (1/n)Σxᵢ = X̄ &nbsp;&nbsp; ← The MLE is just the sample mean!
        </div>""", unsafe_allow_html=True)

        # Interactive MLE
        st.markdown("#### 🎮 MLE Visualizer: Exponential Distribution")
        col1, col2 = st.columns([1, 2])
        with col1:
            true_lambda = st.slider("True rate λ", 0.5, 3.0, 1.0)
            n_obs_mle = st.slider("Sample size n", 5, 200, 30)
            if st.button("Generate new sample"):
                st.session_state['mle_data'] = np.random.exponential(1/true_lambda, n_obs_mle)
            if 'mle_data' not in st.session_state:
                st.session_state['mle_data'] = np.random.exponential(1/true_lambda, n_obs_mle)
            data_mle = st.session_state['mle_data']
            mle_lambda = 1 / np.mean(data_mle)
            st.markdown(f"""
            <div class='thm-box'>
            True λ = {true_lambda:.2f}<br>
            MLE λ̂ = {mle_lambda:.3f}<br>
            Error = {abs(mle_lambda-true_lambda):.3f}
            </div>""", unsafe_allow_html=True)
        with col2:
            lambda_range = np.linspace(0.1, 5, 200)
            loglik = [np.sum(np.log(l) - l * data_mle) for l in lambda_range]
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=lambda_range, y=loglik, line=dict(color="#3b82f6", width=2), name="Log-likelihood"))
            fig.add_vline(x=mle_lambda, line_dash="dash", line_color="red",
                annotation_text=f"MLE λ̂={mle_lambda:.3f}")
            fig.add_vline(x=true_lambda, line_dash="dot", line_color="green",
                annotation_text=f"True λ={true_lambda}")
            fig.update_layout(height=300, xaxis_title="λ", yaxis_title="ℓ(λ)",
                title="Log-Likelihood Function",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)

    # ── TAB 3: Method of Moments ──────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">Method of Moments (MOM)</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 The Method of Moments</b><br>
        Match theoretical moments to sample moments:<br><br>
        Population k-th moment: αₖ(θ) = E[Xᵏ]<br>
        Sample k-th moment: α̂ₖ = (1/n) Σ Xᵢᵏ<br><br>
        Set αₖ(θ̂) = α̂ₖ and solve for θ̂.
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 MOM for Normal Distribution N(μ, σ²)</b><br>
        We have 2 unknowns (μ, σ²), so we need 2 equations.<br><br>
        1st moment: E[X] = μ &nbsp;&nbsp;→&nbsp;&nbsp; Set equal to X̄ &nbsp;&nbsp;→&nbsp;&nbsp; μ̂ = X̄<br>
        2nd moment: E[X²] = μ² + σ² &nbsp;&nbsp;→&nbsp;&nbsp; Set equal to (1/n)ΣXᵢ²<br><br>
        Solving: σ̂² = (1/n)ΣXᵢ² − X̄² = (1/n)Σ(Xᵢ − X̄)²<br><br>
        Note: This is slightly biased — we usually prefer S² = (1/(n-1))Σ(Xᵢ-X̄)² in practice!
        </div>""", unsafe_allow_html=True)

    # ── TAB 4: Confidence Intervals ───────────────────────────────────────────
    with tab4:
        st.markdown('<div class="section-header">Confidence Intervals</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 What is a Confidence Interval?</b><br>
        A (1−α)×100% CI is an interval (L, U) such that:<br>
        P(θ ∈ (L, U)) = 1 − α<br><br>
        <b>IMPORTANT interpretation:</b> "If we repeated this experiment many times, 95% of the
        CIs we build would contain the true θ." — NOT "there's a 95% chance θ is in THIS specific interval."
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 t-Interval (σ unknown, normal data)</b><br>
            x̄ ± t_{α/2, n−1} · (s/√n)<br><br>
            Use when: σ unknown, data is Normal (or n is small)
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 z-Interval (large sample or σ known)</b><br>
            x̄ ± z_{α/2} · (σ/√n) &nbsp;&nbsp;or&nbsp;&nbsp; x̄ ± z_{α/2} · (s/√n)<br><br>
            Use when: σ known, or n is large (CLT applies)
            </div>""", unsafe_allow_html=True)

        # CI Calculator
        st.markdown("#### 🧮 Confidence Interval Calculator")
        col1, col2, col3 = st.columns(3)
        with col1:
            xbar_ci = st.number_input("Sample mean x̄", value=100.0)
            s_ci = st.number_input("Sample std dev s", value=15.0, min_value=0.01)
        with col2:
            n_ci = st.number_input("Sample size n", value=25, min_value=2)
            alpha_ci = st.selectbox("Significance level α", [0.10, 0.05, 0.01])
        with col3:
            test_type = st.selectbox("Use:", ["t-interval (σ unknown)", "z-interval (large n or σ known)"])
            sigma_known = st.number_input("σ (if known)", value=15.0, min_value=0.01) if "z" in test_type else None

        se = (s_ci if sigma_known is None else sigma_known) / np.sqrt(n_ci)
        if "t" in test_type:
            critical = stats.t.ppf(1 - alpha_ci/2, n_ci - 1)
            dist_name = f"t({n_ci-1})"
        else:
            critical = stats.norm.ppf(1 - alpha_ci/2)
            dist_name = "Normal"

        margin = critical * se
        ci_low, ci_high = xbar_ci - margin, xbar_ci + margin

        st.markdown(f"""
        <div class='thm-box'>
        <b>Results</b><br>
        Critical value ({dist_name}): {critical:.4f}<br>
        Margin of error: {margin:.4f}<br>
        <b>{int((1-alpha_ci)*100)}% Confidence Interval: ({ci_low:.4f}, {ci_high:.4f})</b>
        </div>""", unsafe_allow_html=True)

        # Visualize many CIs
        st.markdown("#### 🎮 Repeated Sampling Simulator")
        col1, col2 = st.columns([1, 2])
        with col1:
            true_mu_ci = st.slider("True population μ", 85.0, 115.0, 100.0)
            true_sigma_ci = st.slider("True σ", 5.0, 25.0, 15.0)
            n_rep = st.slider("Sample size per interval", 5, 100, 25)
            n_intervals = st.slider("Number of intervals", 20, 100, 50)
            alpha_sim = st.selectbox("α for simulation", [0.05, 0.10, 0.01])
        with col2:
            np.random.seed(10)
            samples_ci = np.random.normal(true_mu_ci, true_sigma_ci, (n_intervals, n_rep))
            means_ci = samples_ci.mean(axis=1)
            stds_ci = samples_ci.std(axis=1, ddof=1)
            t_crit = stats.t.ppf(1 - alpha_sim/2, n_rep - 1)
            margins_ci = t_crit * stds_ci / np.sqrt(n_rep)
            lows = means_ci - margins_ci
            highs = means_ci + margins_ci
            contains = (lows <= true_mu_ci) & (highs >= true_mu_ci)
            coverage = contains.mean() * 100

            fig = go.Figure()
            for i in range(n_intervals):
                color = "#10b981" if contains[i] else "#ef4444"
                fig.add_trace(go.Scatter(x=[lows[i], highs[i]], y=[i+1, i+1],
                    mode="lines", line=dict(color=color, width=2), showlegend=False))
                fig.add_trace(go.Scatter(x=[means_ci[i]], y=[i+1],
                    mode="markers", marker=dict(color=color, size=5), showlegend=False))
            fig.add_vline(x=true_mu_ci, line_dash="dash", line_color="black",
                line_width=2, annotation_text=f"True μ={true_mu_ci}")
            fig.update_layout(height=400, title=f"Coverage: {coverage:.1f}% (expected {(1-alpha_sim)*100:.0f}%)",
                xaxis_title="μ", yaxis_title="Sample #",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 5: HYPOTHESIS TESTING
# ══════════════════════════════════════════════════════════════════════════════
elif page == "⚖️ Ch5: Hypothesis Testing":
    st.title("⚖️ Chapter 5: Hypothesis Testing")
    st.markdown("*Is the evidence strong enough to say something has changed?*")

    tab1, tab2, tab3, tab4 = st.tabs([
        "🏗️ Framework", "📊 Tests for Mean", "📐 Tests for Variance", "🧮 Interactive Tester"
    ])

    # ── TAB 1: Framework ──────────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">The Hypothesis Testing Framework</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 The Big Picture (Think of a Trial in Court)</b><br>
        • H₀ (null hypothesis) = "defendant is innocent" — we assume this until proven otherwise<br>
        • H₁ (alternative hypothesis) = "defendant is guilty" — we need EVIDENCE to switch to this<br>
        • p-value = how strong is the evidence against H₀?<br>
        • If evidence is overwhelming (p-value < α), we "reject H₀"
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='def-box'>
            <b>🔵 Steps in Hypothesis Testing</b><br>
            1. State H₀ and H₁<br>
            2. Choose significance level α (usually 0.05)<br>
            3. Compute test statistic from data<br>
            4. Find p-value<br>
            5. Decision: if p-value < α, reject H₀
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='warn-box'>
            <b>⚠️ Type I and Type II Errors</b><br>
            | | H₀ True | H₀ False |<br>
            |Accept H₀| ✓ | Type II (β) |<br>
            |Reject H₀| Type I (α) | ✓ |<br><br>
            α = P(reject H₀ | H₀ is true) = significance level<br>
            β = P(accept H₀ | H₀ is false)<br>
            Power = 1 − β
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 p-value Interpretation</b><br>
        The p-value is NOT "the probability that H₀ is true."<br>
        It IS: "Assuming H₀ is true, how likely is it to see data this extreme or more extreme?"<br><br>
        Small p-value (< α): The data would be very surprising if H₀ were true → Reject H₀<br>
        Large p-value (≥ α): The data is consistent with H₀ → Fail to reject H₀
        </div>""", unsafe_allow_html=True)

        # p-value visualization
        st.markdown("#### 🎨 Visual Guide: p-value and Critical Region")
        test_stat_demo = st.slider("Test statistic value", -4.0, 4.0, 2.1, 0.1)
        alpha_demo = st.selectbox("α (significance level)", [0.05, 0.01, 0.10])
        test_dir = st.radio("Alternative hypothesis H₁:", ["Two-sided (≠)", "Upper tail (>)", "Lower tail (<)"])

        x_norm = np.linspace(-4, 4, 400)
        y_norm = stats.norm.pdf(x_norm)

        if test_dir == "Two-sided (≠)":
            crit = stats.norm.ppf(1 - alpha_demo/2)
            pval = 2 * (1 - stats.norm.cdf(abs(test_stat_demo)))
            mask_rej1 = x_norm <= -crit
            mask_rej2 = x_norm >= crit
        elif test_dir == "Upper tail (>)":
            crit = stats.norm.ppf(1 - alpha_demo)
            pval = 1 - stats.norm.cdf(test_stat_demo)
            mask_rej1 = x_norm <= -100
            mask_rej2 = x_norm >= crit
        else:
            crit = stats.norm.ppf(alpha_demo)
            pval = stats.norm.cdf(test_stat_demo)
            mask_rej1 = x_norm <= crit
            mask_rej2 = x_norm >= 100

        fig = go.Figure()
        fig.add_trace(go.Scatter(x=x_norm, y=y_norm, fill="tozeroy",
            fillcolor="rgba(59,130,246,0.15)", line=dict(color="#3b82f6"), name="H₀ Distribution"))
        fig.add_trace(go.Scatter(x=x_norm[mask_rej1], y=y_norm[mask_rej1], fill="tozeroy",
            fillcolor="rgba(239,68,68,0.5)", line=dict(width=0), name="Rejection Region"))
        fig.add_trace(go.Scatter(x=x_norm[mask_rej2], y=y_norm[mask_rej2], fill="tozeroy",
            fillcolor="rgba(239,68,68,0.5)", line=dict(width=0), showlegend=False))
        fig.add_vline(x=test_stat_demo, line_dash="dash", line_color="black", line_width=2,
            annotation_text=f"T={test_stat_demo}", annotation_position="top right")
        decision = "Reject H₀" if pval < alpha_demo else "Fail to Reject H₀"
        color_dec = "red" if pval < alpha_demo else "green"
        fig.update_layout(height=350, title=f"p-value = {pval:.4f} | α = {alpha_demo} | Decision: {decision}",
            title_font_color=color_dec, plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig, use_container_width=True)

    # ── TAB 2: Tests for Mean ─────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">Tests for the Mean</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 z-Test (σ known, or large n)</b><br>
            H₀: μ = μ₀<br>
            Test statistic: Z₀ = (X̄ − μ₀) / (σ/√n)<br><br>
            Under H₀, Z₀ ~ N(0,1)<br><br>
            Reject H₀ if |Z₀| > z_{α/2} (two-sided)<br>
            p-value = 2(1 − Φ(|Z₀|))
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 t-Test (σ unknown, normal data)</b><br>
            H₀: μ = μ₀<br>
            Test statistic: t₀ = (X̄ − μ₀) / (S/√n)<br><br>
            Under H₀, t₀ ~ t(n−1)<br><br>
            Reject H₀ if |t₀| > t_{α/2, n−1} (two-sided)<br>
            p-value = 2P(T > |t₀|) for T ~ t(n−1)
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='ex-box'>
        <b>🩷 Bottle Pressure Example (from class)</b><br>
        H₀: μ = 175 psi &nbsp;&nbsp; H₁: μ > 175 psi (upper-tailed test)<br>
        σ = 10 psi (known), n = 25<br><br>
        Suppose x̄ = 178:<br>
        Z₀ = (178 − 175) / (10/√25) = 3/2 = 1.5<br>
        p-value = P(Z > 1.5) = 1 − Φ(1.5) ≈ 0.067<br><br>
        If α = 0.05: Since 0.067 > 0.05, we FAIL to reject H₀.
        If α = 0.10: Since 0.067 < 0.10, we REJECT H₀.
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='key-box'>
        <b>🟡 When to use which test?</b><br>
        • σ known → z-test<br>
        • σ unknown, data Normal → t-test<br>
        • σ unknown, n large (n > 30) → z-test approximation works<br>
        • Two samples, equal variances → pooled t-test<br>
        • Two samples, unequal variances → Welch's t-test
        </div>""", unsafe_allow_html=True)

        # Two-sample test
        st.markdown("#### 🔬 Two-Sample t-Test")
        col1, col2 = st.columns(2)
        with col1:
            n1_ts = st.number_input("n₁", value=15, min_value=2)
            xbar1_ts = st.number_input("x̄₁", value=52.0)
            s1_ts = st.number_input("s₁", value=5.0, min_value=0.01)
        with col2:
            n2_ts = st.number_input("n₂", value=12, min_value=2)
            xbar2_ts = st.number_input("x̄₂", value=49.0)
            s2_ts = st.number_input("s₂", value=6.0, min_value=0.01)

        alpha_ts = st.selectbox("α", [0.05, 0.01, 0.10], key="alpha_ts")
        equal_var = st.checkbox("Assume equal variances (pooled t-test)")

        if equal_var:
            sp2 = ((n1_ts-1)*s1_ts**2 + (n2_ts-1)*s2_ts**2) / (n1_ts + n2_ts - 2)
            sp = np.sqrt(sp2)
            t_stat = (xbar1_ts - xbar2_ts) / (sp * np.sqrt(1/n1_ts + 1/n2_ts))
            df_ts = n1_ts + n2_ts - 2
        else:
            se_diff = np.sqrt(s1_ts**2/n1_ts + s2_ts**2/n2_ts)
            t_stat = (xbar1_ts - xbar2_ts) / se_diff
            nu = (s1_ts**2/n1_ts + s2_ts**2/n2_ts)**2 / ((s1_ts**2/n1_ts)**2/(n1_ts-1) + (s2_ts**2/n2_ts)**2/(n2_ts-1))
            df_ts = nu

        pval_ts = 2 * (1 - stats.t.cdf(abs(t_stat), df_ts))
        decision_ts = "Reject H₀ (difference is significant)" if pval_ts < alpha_ts else "Fail to Reject H₀ (not significant)"

        st.markdown(f"""
        <div class='thm-box'>
        t-statistic = {t_stat:.4f} &nbsp;&nbsp; df = {df_ts:.1f}<br>
        p-value = {pval_ts:.4f}<br>
        <b>Decision (α={alpha_ts}): {decision_ts}</b>
        </div>""", unsafe_allow_html=True)

    # ── TAB 3: Variance Tests ─────────────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">Tests for Variance & Proportions</div>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 Chi-Square Test for Variance</b><br>
            H₀: σ² = σ₀²<br>
            Test statistic: χ²₀ = (n−1)S²/σ₀² ~ χ²(n−1) under H₀<br><br>
            Two-sided: Reject if χ²₀ < χ²_{α/2,n−1} or χ²₀ > χ²_{1−α/2,n−1}<br><br>
            ⚠️ Requires NORMAL data — very sensitive to normality assumption!
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='thm-box'>
            <b>🟢 z-Test for Proportion</b><br>
            H₀: p = p₀<br>
            Test statistic: Z₀ = (p̂ − p₀) / √(p₀(1−p₀)/n)<br><br>
            Large sample: np₀ ≥ 5 and n(1−p₀) ≥ 5 needed<br>
            Under H₀, Z₀ ~ N(0,1)
            </div>""", unsafe_allow_html=True)

        # F-test
        st.markdown("""
        <div class='thm-box'>
        <b>🟢 F-Test for Equality of Two Variances</b><br>
        H₀: σ₁² = σ₂²<br>
        Test statistic: F₀ = S₁²/S₂² ~ F(n₁−1, n₂−1) under H₀<br><br>
        Reject H₀ if F₀ < F_{α/2, n₁−1, n₂−1} or F₀ > F_{1−α/2, n₁−1, n₂−1}
        </div>""", unsafe_allow_html=True)

    # ── TAB 4: Interactive Tester ─────────────────────────────────────────────
    with tab4:
        st.markdown('<div class="section-header">🧮 Full Hypothesis Test Solver</div>', unsafe_allow_html=True)

        test_choice = st.selectbox("Choose test:", [
            "One-Sample t-test (μ)", "One-Sample z-test (μ, σ known)",
            "One-Sample χ² test (σ²)", "One-Sample z-test (proportion p)"
        ])

        col1, col2 = st.columns(2)
        with col1:
            if "t-test" in test_choice:
                x_bar = st.number_input("Sample mean x̄", value=178.0)
                s_val = st.number_input("Sample std dev s", value=10.0)
                n_val = st.number_input("n", value=25)
                mu0_val = st.number_input("Hypothesized μ₀", value=175.0)
                alt = st.radio("H₁", ["μ ≠ μ₀", "μ > μ₀", "μ < μ₀"])
                alpha_val = st.selectbox("α", [0.05, 0.01, 0.10])
                t_stat_v = (x_bar - mu0_val) / (s_val / np.sqrt(n_val))
                df_v = n_val - 1
                if alt == "μ ≠ μ₀":
                    pval_v = 2 * (1 - stats.t.cdf(abs(t_stat_v), df_v))
                elif alt == "μ > μ₀":
                    pval_v = 1 - stats.t.cdf(t_stat_v, df_v)
                else:
                    pval_v = stats.t.cdf(t_stat_v, df_v)
                stat_name, stat_val = "t₀", t_stat_v
            elif "z-test (μ" in test_choice:
                x_bar = st.number_input("Sample mean x̄", value=178.0)
                sigma_known = st.number_input("Known σ", value=10.0)
                n_val = st.number_input("n", value=25)
                mu0_val = st.number_input("Hypothesized μ₀", value=175.0)
                alt = st.radio("H₁", ["μ ≠ μ₀", "μ > μ₀", "μ < μ₀"])
                alpha_val = st.selectbox("α", [0.05, 0.01, 0.10])
                z_stat_v = (x_bar - mu0_val) / (sigma_known / np.sqrt(n_val))
                if alt == "μ ≠ μ₀":
                    pval_v = 2 * (1 - stats.norm.cdf(abs(z_stat_v)))
                elif alt == "μ > μ₀":
                    pval_v = 1 - stats.norm.cdf(z_stat_v)
                else:
                    pval_v = stats.norm.cdf(z_stat_v)
                stat_name, stat_val = "Z₀", z_stat_v
            elif "χ²" in test_choice:
                s_val_chi = st.number_input("Sample std dev s", value=5.0)
                n_val = st.number_input("n", value=20)
                sigma0 = st.number_input("Hypothesized σ₀", value=4.0)
                alt = st.radio("H₁", ["σ² ≠ σ₀²", "σ² > σ₀²", "σ² < σ₀²"])
                alpha_val = st.selectbox("α", [0.05, 0.01, 0.10])
                chi_stat = (n_val - 1) * s_val_chi**2 / sigma0**2
                df_chi_v = n_val - 1
                if alt == "σ² ≠ σ₀²":
                    pval_v = 2 * min(stats.chi2.cdf(chi_stat, df_chi_v), 1 - stats.chi2.cdf(chi_stat, df_chi_v))
                elif alt == "σ² > σ₀²":
                    pval_v = 1 - stats.chi2.cdf(chi_stat, df_chi_v)
                else:
                    pval_v = stats.chi2.cdf(chi_stat, df_chi_v)
                stat_name, stat_val = "χ²₀", chi_stat
            else:
                p_hat_v = st.number_input("Sample proportion p̂", value=0.55)
                n_val = st.number_input("n", value=100)
                p0_v = st.number_input("Hypothesized p₀", value=0.5)
                alt = st.radio("H₁", ["p ≠ p₀", "p > p₀", "p < p₀"])
                alpha_val = st.selectbox("α", [0.05, 0.01, 0.10])
                z_prop = (p_hat_v - p0_v) / np.sqrt(p0_v * (1-p0_v) / n_val)
                if alt == "p ≠ p₀":
                    pval_v = 2 * (1 - stats.norm.cdf(abs(z_prop)))
                elif alt == "p > p₀":
                    pval_v = 1 - stats.norm.cdf(z_prop)
                else:
                    pval_v = stats.norm.cdf(z_prop)
                stat_name, stat_val = "Z₀", z_prop

        with col2:
            decision_v = "✅ Reject H₀" if pval_v < alpha_val else "❌ Fail to Reject H₀"
            bg_col = "#d1fae5" if pval_v >= alpha_val else "#fee2e2"
            st.markdown(f"""
            <div style='background:{bg_col}; padding:20px; border-radius:10px; color:#0f172a;'>
            <h3>Results</h3>
            <b>Test Statistic {stat_name}</b> = {stat_val:.4f}<br><br>
            <b>p-value</b> = {pval_v:.6f}<br><br>
            <b>α</b> = {alpha_val}<br><br>
            <h2>{decision_v}</h2>
            </div>""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# CHAPTER 6: LINEAR REGRESSION
# ══════════════════════════════════════════════════════════════════════════════
elif page == "📈 Ch6: Linear Regression":
    st.title("📈 Chapter 6: Linear Models & Regression")
    st.markdown("*Find the best line through data to understand and predict relationships.*")

    tab1, tab2, tab3 = st.tabs(["📏 Simple Linear Regression", "🔬 Multiple Regression", "🎮 Interactive"])

    # ── TAB 1 ─────────────────────────────────────────────────────────────────
    with tab1:
        st.markdown('<div class="section-header">Simple Linear Regression</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 The Model</b><br>
        Yᵢ = β₀ + β₁Xᵢ + εᵢ &nbsp;&nbsp; where εᵢ ~ N(0, σ²) i.i.d.<br><br>
        • β₀ = intercept (value of Y when X=0)<br>
        • β₁ = slope (how much Y changes per unit increase in X)<br>
        • εᵢ = random error (unexplained variation)
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 Ordinary Least Squares (OLS) — How we find β₀ and β₁</b><br>
        Minimize the sum of squared residuals: min Σ(Yᵢ − β₀ − β₁Xᵢ)²<br><br>
        Solution:<br>
        β̂₁ = Σ(Xᵢ − X̄)(Yᵢ − Ȳ) / Σ(Xᵢ − X̄)² = S_{XY} / S_{XX}<br>
        β̂₀ = Ȳ − β̂₁ X̄
        </div>""", unsafe_allow_html=True)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 Assumptions (LINE)</b><br>
            <b>L</b>inearity — true relationship is linear<br>
            <b>I</b>ndependence — errors independent<br>
            <b>N</b>ormality — errors ~ N(0, σ²)<br>
            <b>E</b>qual variance — σ² doesn't change with X
            </div>""", unsafe_allow_html=True)
        with col2:
            st.markdown("""
            <div class='key-box'>
            <b>🟡 R² — Coefficient of Determination</b><br>
            R² = 1 − SS_Res / SS_Total<br>
            R² = (variance explained by model) / (total variance)<br><br>
            R² = 1: Perfect fit<br>
            R² = 0: Model explains nothing
            </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='tip-box'>
        <b>🟣 Connection to MLE</b><br>
        When errors are Normal: OLS estimates are IDENTICAL to MLE estimates!<br>
        Minimizing squared residuals = maximizing likelihood of Normal errors
        </div>""", unsafe_allow_html=True)

    # ── TAB 2 ─────────────────────────────────────────────────────────────────
    with tab2:
        st.markdown('<div class="section-header">Multiple Linear Regression</div>', unsafe_allow_html=True)

        st.markdown("""
        <div class='def-box'>
        <b>🔵 The Multiple Regression Model</b><br>
        Yᵢ = β₀ + β₁Xᵢ₁ + β₂Xᵢ₂ + ... + βₖXᵢₖ + εᵢ<br><br>
        In matrix form: Y = Xβ + ε<br><br>
        OLS estimate: β̂ = (X'X)⁻¹ X'Y
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='thm-box'>
        <b>🟢 Gauss-Markov Theorem</b><br>
        Under the OLS assumptions, β̂ is the <b>Best Linear Unbiased Estimator (BLUE)</b>.<br>
        Among all unbiased linear estimators, OLS has minimum variance.
        </div>""", unsafe_allow_html=True)

        st.markdown("""
        <div class='warn-box'>
        <b>⚠️ Interpretation of Coefficients</b><br>
        β̂ⱼ = "The expected change in Y for a 1-unit increase in Xⱼ, <b>holding all other predictors constant</b>"<br><br>
        This "all else equal" interpretation is crucial and different from simple regression!
        </div>""", unsafe_allow_html=True)

    # ── TAB 3: Interactive Regression ─────────────────────────────────────────
    with tab3:
        st.markdown('<div class="section-header">🎮 Interactive Regression Lab</div>', unsafe_allow_html=True)

        col1, col2 = st.columns([1, 2])
        with col1:
            true_b0 = st.slider("True β₀ (intercept)", -10.0, 10.0, 2.0)
            true_b1 = st.slider("True β₁ (slope)", -3.0, 3.0, 1.5)
            noise_lvl = st.slider("Noise level σ", 0.1, 5.0, 1.5)
            n_reg = st.slider("Sample size n", 10, 200, 50)
            if st.button("🔄 Generate New Data"):
                st.session_state['reg_seed'] = np.random.randint(0, 1000)
            seed_reg = st.session_state.get('reg_seed', 42)
            np.random.seed(seed_reg)
            X_reg = np.random.uniform(-3, 3, n_reg)
            eps_reg = np.random.normal(0, noise_lvl, n_reg)
            Y_reg = true_b0 + true_b1 * X_reg + eps_reg
            # OLS
            X_mat = np.column_stack([np.ones(n_reg), X_reg])
            beta_hat = np.linalg.lstsq(X_mat, Y_reg, rcond=None)[0]
            b0_hat, b1_hat = beta_hat
            Y_pred = b0_hat + b1_hat * X_reg
            ss_res = np.sum((Y_reg - Y_pred)**2)
            ss_tot = np.sum((Y_reg - np.mean(Y_reg))**2)
            r2 = 1 - ss_res / ss_tot
            st.markdown(f"""
            <div class='thm-box'>
            <b>Estimated vs True</b><br>
            β₀: true={true_b0}, est={b0_hat:.3f}<br>
            β₁: true={true_b1}, est={b1_hat:.3f}<br>
            R² = {r2:.4f}
            </div>""", unsafe_allow_html=True)
        with col2:
            x_line = np.linspace(-3.5, 3.5, 100)
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=X_reg, y=Y_reg, mode="markers",
                marker=dict(color="#3b82f6", size=7, opacity=0.7), name="Data"))
            fig.add_trace(go.Scatter(x=x_line, y=true_b0 + true_b1*x_line,
                mode="lines", line=dict(color="green", dash="dash", width=2), name=f"True line"))
            fig.add_trace(go.Scatter(x=x_line, y=b0_hat + b1_hat*x_line,
                mode="lines", line=dict(color="red", width=2), name=f"OLS fit"))
            for i in range(n_reg):
                fig.add_shape(type="line", x0=X_reg[i], y0=Y_reg[i], x1=X_reg[i], y1=Y_pred[i],
                    line=dict(color="rgba(239,68,68,0.3)", width=1))
            fig.update_layout(height=400, xaxis_title="X", yaxis_title="Y",
                title=f"OLS Regression | R²={r2:.4f}",
                plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig, use_container_width=True)


# ══════════════════════════════════════════════════════════════════════════════
# PRACTICE QUIZ
# ══════════════════════════════════════════════════════════════════════════════
elif page == "🧪 Practice Quiz":
    st.title("🧪 Practice Quiz")
    st.markdown("*Test your understanding! Select an answer and check it.*")

    quiz_questions = [
        {
            "q": "1. If A and B are independent events with P(A)=0.4 and P(B)=0.5, what is P(A∩B)?",
            "options": ["0.90", "0.20", "0.10", "0.40"],
            "answer": "0.20",
            "explanation": "For independent events: P(A∩B) = P(A)·P(B) = 0.4 × 0.5 = 0.20"
        },
        {
            "q": "2. X ~ Binomial(n=10, p=0.3). What is E[X]?",
            "options": ["0.3", "3.0", "2.1", "7.0"],
            "answer": "3.0",
            "explanation": "For Binomial: E[X] = np = 10 × 0.3 = 3.0"
        },
        {
            "q": "3. For X ~ Exponential(λ=2), what is E[X]?",
            "options": ["2", "1/2", "4", "1/4"],
            "answer": "1/2",
            "explanation": "For Exponential(λ): E[X] = 1/λ = 1/2 = 0.5"
        },
        {
            "q": "4. The sample mean X̄ is an estimator of μ. What is Var(X̄)?",
            "options": ["σ²", "σ²/n", "σ/n", "σ²·n"],
            "answer": "σ²/n",
            "explanation": "Var(X̄) = Var((X₁+...+Xₙ)/n) = nσ²/n² = σ²/n"
        },
        {
            "q": "5. A p-value of 0.03 with α=0.05 means you should:",
            "options": ["Fail to reject H₀", "Reject H₀", "Accept H₀", "Need more data"],
            "answer": "Reject H₀",
            "explanation": "Since p-value (0.03) < α (0.05), we reject H₀."
        },
        {
            "q": "6. For large n, Binomial(n,p) can be approximated by:",
            "options": ["Exponential", "Uniform", "Normal", "Gamma"],
            "answer": "Normal",
            "explanation": "By the CLT, Binomial(n,p) → Normal(np, np(1-p)) as n→∞"
        }
    ]

    score = 0
    for i, q in enumerate(quiz_questions):
        st.markdown(f"**{q['q']}**")
        user_ans = st.radio("", q["options"], key=f"q{i}", index=None)
        if user_ans:
            if user_ans == q["answer"]:
                st.success(f"✅ Correct! {q['explanation']}")
                score += 1
            else:
                st.error(f"❌ Not quite. {q['explanation']}")
        st.markdown("---")

    if all(st.session_state.get(f"q{i}") for i in range(len(quiz_questions))):
        pct = score / len(quiz_questions) * 100
        if pct >= 80:
            st.balloons()
            st.success(f"🎉 Score: {score}/{len(quiz_questions)} ({pct:.0f}%) — Excellent!")
        elif pct >= 60:
            st.warning(f"📚 Score: {score}/{len(quiz_questions)} ({pct:.0f}%) — Good effort, keep reviewing!")
        else:
            st.error(f"💪 Score: {score}/{len(quiz_questions)} ({pct:.0f}%) — Keep studying, you'll get it!")
