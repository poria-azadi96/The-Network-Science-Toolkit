# Module 3 Summary Report & Audit Verdict

- **Dataset Mode:** Compact Classroom Subsample (`arxiv`: $N=600, E=2090$; full arXiv Hep-Th benchmarks span $N\sim 27,000+$ for higher Vuong power).
- **CSN Power-Law Fit:** $\hat{\alpha} = 1.851$, $k_{\min} = 3$, $p_{\mathrm{KS}} = 0.967$.
- **Vuong Model Comparison:** vs. Log-Normal $R=28.54$ ($p=0.000$); vs. Weibull $R=41.60$ ($p=0.000$).
- **OLS Failure:** Linearly binned log-log OLS returns bin-sensitive $\alpha_{\mathrm{OLS}} = 1.40$.
- **Plain-English Verdict:** Never eyeball a log-log plot or run OLS on histogram bins; always pair CCDF + CSN MLE + KS bootstrap + Vuong test, and never claim BA mechanism from degree shape alone.

### Module 3 Executable Audit Card

| Check | Status | Metric | Interpretation |
| :--- | :---: | :--- | :--- |
| 8. Heavy-Tail CSN + Vuong | **PASS** | `alpha=1.85, k_min=3, p_KS=0.97, Vuong_R=28.54 (p=0.00)` | Tail passes CSN goodness-of-fit (p_KS >= 0.10) and is not outperformed by Log-Normal. |
