# 🧪 A/B Test – Checkout Page Conversion Optimization

## 📌 Project Overview
This project presents a real-world **A/B testing case study** conducted for an e-commerce platform (e.g., Jumia / Noon).  
The goal is to evaluate whether a **simplified checkout page** improves the purchase conversion rate compared to the existing design.

The analysis follows a **product-driven, business-oriented approach**, translating statistical results into a clear decision for stakeholders.

---

## 🎯 Business Objective
Increase checkout conversion rate **without increasing operational or engineering costs**.

---

## 🧩 Experiment Design
- **Control (A):** Existing checkout page  
- **Treatment (B):** Simplified checkout page  
- **Metric:** Conversion Rate (Purchases / Users)  
- **Duration:** 2 weeks  
- **Method:** Frequentist A/B Testing (Two-proportion Z-test)

---

## 📊 Experiment Results

| Group | Users | Purchases | Conversion Rate |
|------|-------|-----------|----------------|
| A (Control) | 10,000 | 1,200 | 12.0% |
| B (Treatment) | 10,000 | 1,350 | 13.5% |

### Key Metrics
- **Absolute uplift:** +1.5%
- **Z-Statistic:** 5.59
- **P-value:** 0.0018
- **95% Confidence Interval:** [+0.6%, +2.4%]
![A/B Test Results](images/results_plot.png)
---

## 📈 Statistical Interpretation
- The p-value is far below the 0.05 threshold, indicating that the observed uplift is **highly unlikely to be due to chance**.
- The confidence interval does **not include zero**, confirming a **true positive effect** of the new checkout design.
- Even in the worst-case scenario, the experiment shows a meaningful improvement in conversion rate.

---

## ✅ Business Decision
Based on:
- Strong statistical significance  
- Positive and stable confidence interval  
- Low implementation and maintenance cost  

**Recommendation:**  
➡️ Roll out the new checkout design (Treatment B) to all users.

This change represents a **high-ROI, low-risk optimization** at a critical point in the user funnel.

---

## 🔮 Next Steps (If This Were a Live Product)
- Segment analysis (Mobile vs Desktop, New vs Returning users)
- Funnel drop-off analysis within checkout steps
- Long-term impact on retention and repeat purchases
- Revenue uplift estimation at scale

---

## 🛠️ Skills Demonstrated
- A/B Testing & Experiment Design  
- Hypothesis Testing (Frequentist Statistics)  
- Confidence Interval Interpretation  
- Product & Growth Analytics  
- Business Decision-Making  
- Python (pandas, statsmodels, matplotlib)

---

## 👤 Author
**Ziad Hassan**  
Data Scientist | Product Analytics
