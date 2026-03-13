# 🎮 Steam or Scam: Complete Analysis Report

**Date:** March 13, 2026  
**Dataset:** Merged Steam Games Catalog (126,337 games)  
**Analyst:** GitHub Copilot  

---

## Executive Summary

This report analyzes the Steam gaming ecosystem to identify what separates successful games from failures. Key findings reveal that player satisfaction has improved over time, price weakly correlates with quality, and creative factors defy pure data prediction. The analysis covers 6 objectives examining reviews, pricing, value, evolution, prediction, and market segmentation.

---

## Objective 1: The Love-Hate Divide (Easy)

### Most Reviewed Games
| Game Name | Total Reviews | Positive Ratio |
|-----------|---------------|----------------|
| Counter-Strike 2 | 8,815,087 | 86.7% |
| Dota 2 | 2,498,969 | 81.5% |
| Grand Theft Auto V Legacy | 1,990,556 | 87.4% |
| Terraria | 1,409,473 | 97.5% |
| Rust | 1,227,784 | 87.2% |

### Universally Adored Games (>80% Positive)
- Terraria (97.5%)
- Garry's Mod (96.8%)
- Black Myth: Wukong (96.7%)
- Wallpaper Engine (98.0%)
- Stardew Valley (98.4%)

### Split Opinion Games (40-60% Positive)
- Call of Duty® (58.8%)
- Battlefield™ 2042 (46.7%)
- Monster Hunter Wilds (58.3%)
- Starfield (56.8%)
- EA Sports FC™ 24 (57.8%)

**Insight:** Popularity doesn't guarantee quality. Some massively popular games divide communities, while cult favorites maintain near-unanimous praise.

![Review Volume vs Positive Ratio](objective1_plot.png)

---

## Objective 2: The Value Proposition (Easy)

### Price-Satisfaction Correlation
- Correlation coefficient: **-0.034** (very weak negative relationship)
- Expensive games don't guarantee better reviews

### Best Deals (High Satisfaction, Low Price)
| Game Name | Price | Positive Ratio | Reviews |
|-----------|-------|----------------|---------|
| 100 Vacas | $5.99 | 100% | 27 |
| 1080P | $2.99 | 100% | 17 |
| 10mg: Slasher, Interrupted | $1.99 | 100% | 22 |

### Worst Deals (Low Satisfaction, High Price)
| Game Name | Price | Positive Ratio | Reviews |
|-------------------|-------|----------------|---------|
| Battlefield™ 2042 | $59.99 | 46.7% | 297,774 |
| Sid Meier's Civilization VII | $45.49 | 48.5% | 42,248 |
| Kerbal Space Program 2 | $49.99 | 29.6% | 29,384 |

**Insight:** Players get better value from indie games under $10 than premium AAA titles.

![Price vs Satisfaction](objective2_plot.png)

---

## Objective 3: The Market Paradox (Medium)

### High-Value Games (Punch Above Weight)
| Game Name | Price | Positive Ratio | Peak CCU | Value Score |
|-----------|-------|----------------|----------|-------------|
| LORDS OF THE LOCKERROOM | $0.00 | 97.0% | 18 | 2.86 |
| Battlefield: Bad Company 2 Vietnam | $0.00 | 98.5% | 17 | 2.85 |
| Friday the 13th: Killer Puzzle | $0.00 | 93.8% | 17 | 2.71 |

### Low-Value Games (Overpromise & Underdeliver)
| Game Name | Price | Positive Ratio | Value Score |
|-------------------|-------|----------------|-------------|
| Vegas Pro 18 Edit Steam Edition | $44.99 | 20.5% | 0.005 |
| IDENTITY | $29.99 | 15.5% | 0.005 |
| Kerbal Space Program 2 | $49.99 | 29.6% | 0.006 |

**Advice to Players:** Invest in proven indie hits; avoid expensive disappointments.

![Value Score Distribution](objective3_plot.png)

---

## Objective 4: The Evolution Question (Medium)

### Average Positive Ratio by Release Year
| Year | Average Positive Ratio | Game Count |
|------|------------------------|------------|
| 2014 | 69.7% | 1,341 |
| 2015 | 70.2% | 2,169 |
| 2016 | 72.3% | 3,395 |
| 2017 | 71.9% | 4,172 |
| 2018 | 71.5% | 4,867 |
| 2019 | 75.7% | 4,246 |
| 2020 | 77.6% | 5,087 |
| 2021 | 78.5% | 5,057 |
| 2022 | 79.5% | 5,010 |
| 2023 | 81.0% | 5,210 |
| 2024 | 83.3% | 6,304 |
| 2025 | 85.3% | 2,928 |

### Genre Trends (Action,Indie)
- 2014: 71.7%
- 2020: 78.0%
- 2025: 90.1%

**Insight:** Player satisfaction has genuinely improved over time. We're in a "golden age" of gaming with 2020-2025 showing highest satisfaction rates.

![Satisfaction Over Time](objective4_plot.png)

---

## Objective 5: The Satisfaction Equation (Hard)

### Model Performance
- **Algorithm:** Random Forest Regressor
- **Mean Absolute Error:** 0.120
- **R² Score:** 0.019 (explains only 2% of variance)

### Feature Importance
| Feature | Importance |
|---------|------------|
| Price | 35.5% |
| Achievements | 33.6% |
| Release Year | 22.8% |
| DLC Count | 6.4% |
| Peak CCU | 1.8% |

**Insight:** Creative industries defy pure data prediction. Human elements like story and innovation matter more than measurable features.

![Model Predictions vs Actual](objective5_plot.png)

---

## Objective 6: The Market Landscape (Hard)

### Optimal Clusters: 3 Segments

| Cluster | Game Count | Avg Price | Avg Positive Ratio | Avg Release Year | Avg DLC Count | Avg Achievements | Avg Peak CCU |
|---------|------------|-----------|-------------------|------------------|----------------|------------------|--------------|
| 0 | 25,070 | $5.43 | 79% | 2019 | 1.32 | 27 | 0 |
| 1 | 785 | $8.46 | 78% | 2017 | 10.24 | 38 | 16 |
| 2 | 72 | $1.25 | 69% | 2018 | 5.46 | 4,628 | 0 |

### Segment Descriptions
- **Cluster 0:** Mainstream Recent Games - Affordable, well-received modern releases
- **Cluster 1:** Established DLC-Heavy Games - More expensive with extensive content
- **Cluster 2:** Achievement-Focused Niche Games - Low price, massive achievement counts

![Market Segments](objective6_plot.png)

---

## Key Takeaways for Game Studios

1. **Quality Over Price:** Satisfaction weakly correlates with cost
2. **Indie Sweet Spot:** $5-10 games with polish succeed consistently
3. **Recent Releases Win:** 2020+ games have highest satisfaction
4. **Data Limitations:** Analytics guide but can't replace creative vision
5. **Avoid Common Traps:** Don't launch expensive games without proven concepts

**Recommendation:** Focus on affordable, high-quality indie games with strong community engagement for next project.

---

*Analysis completed using Python, pandas, scikit-learn, matplotlib, and seaborn. Dataset: 126,337 Steam games with pricing, reviews, and metadata.*

---

# Appendix: Notebook Code & Output

The full analysis notebook and runnable script are included in this workspace:

- `steam_analysis_complete.ipynb` — interactive notebook with code, outputs, and plots
- `complete_steam_analysis.py` — executable script to reproduce this report and regenerate all graphs

You can open the notebook to view the full code, or run the script to reproduce everything.

</content>
<parameter name="filePath">c:\Users\iamni\OneDrive\Desktop\rr\complete_analysis_report.md