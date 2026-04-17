# ISE 5034 — Mathematical Probability & Statistics Study Hub

Interactive Streamlit app for Virginia Tech ISE 5034.

## Chapters Covered
- Ch1: Probability Basics (Sets, Axioms, Conditional Probability, Bayes)
- Ch2: Random Variables (PMF, PDF, CDF, E[X], Var, MGF)
- Ch3: Common Distributions (Bernoulli, Binomial, Poisson, Normal, Gamma)
- Ch4: Statistical Inference (MLE, MOM, Confidence Intervals)
- Ch5: Hypothesis Testing (z/t/chi-square/F tests)
- Ch6: Linear Regression (OLS, Multiple Regression)
- Practice Quiz

## Deployment

### Streamlit Cloud
1. Push to GitHub
2. Go to share.streamlit.io
3. New app → your repo → branch: main → file: app.py
4. Deploy!

### Local Run
```bash
pip install -r requirements.txt
streamlit run app.py
```

## File Structure
```
your-repo/
├── app.py
├── requirements.txt
└── README.md
```

> No version pins in requirements.txt — prevents Streamlit Cloud install conflicts.
