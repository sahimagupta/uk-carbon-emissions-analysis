# UK Local Authority Greenhouse Gas Emissions Analysis

**Analysing 19 years of emissions data to identify which councils are on track for Net Zero 2050**

---

## The Policy Question

The UK's legally binding Net Zero 2050 target requires emissions reductions across every sector and geography. Yet progress across 364 local authorities has been highly uneven. 

**This analysis answers:** Which councils are on track, which need to accelerate, and what is the biggest structural barrier to decarbonisation?

---

## Headline Finding

> **12.6% of UK local authorities are off track for Net Zero** at their current rate of reduction, with transport in rural areas emerging as the biggest structural drag.

Using linear regression on 19 years of data for each council:
- **72.3%** (263 councils) → **On Track**
- **15.1%** (55 councils) → **Need Acceleration**  
- **12.6%** (46 councils) → **Off Track**

📄 **[Download Policy Brief (PDF)](policy_brief.pdf)** *(coming soon)*

---

## Key Statistics

| Metric | Value |
|--------|-------|
| Overall emissions reduction | **45.8%** (2005-2023) |
| Local authorities analysed | 364 |
| Data points | 559,215 |
| Sectors covered | 8 |
| COVID-19 dip (2020) | 8.5% |
| Average transport share | 27.4% |
| Most transport-dependent | Argyll and Bute (55.4%) |

---

## Research Questions

This analysis addresses seven key questions:

| # | Question | Section |
|---|----------|---------|
| 1 | What is the overall trajectory of UK emissions from 2005-2023? | National Trend |
| 2 | Which sectors contribute most to emissions? | Sector Breakdown |
| 3 | Which regions have achieved the greatest reductions? | Regional Comparison |
| 4 | Which local authorities are best and worst performers? | Best & Worst |
| 5 | How does per capita emissions vary across authorities? | Per Capita |
| 6 | What was the COVID-19 impact and has it rebounded? | COVID Impact |
| 7 | Which authorities are most transport-dependent? | Transport |
| 8 | Which councils will miss Net Zero 2050 targets? | 2050 Trajectory |

---

## Visualisations

### 1. National Trend
![National Trend](outputs/01_national_trend.png)
*UK emissions have fallen 45.8% since 2005*

### 2. Sector Breakdown
![Sector Breakdown](outputs/02_sector_breakdown.png)
*Transport and Domestic sectors dominate*

### 3. Regional Comparison
![Regional Comparison](outputs/03_regional_comparison.png)
*Significant variation between regions*

### 4. Best & Worst Councils
![Best Worst Councils](outputs/04_best_worst_councils.png)
*Top performers vs laggards*

### 5. Per Capita Emissions
![Per Capita](outputs/05_per_capita_scatter.png)
*Population vs emissions intensity*

### 6. COVID-19 Impact
![COVID Impact](outputs/06_covid_rebound.png)
*The dip and partial rebound*

### 7. Transport Dependency
![Transport Deep Dive](outputs/07_transport_deepdive.png)
*Rural authorities most affected*

### 8. 2050 Trajectory
![2050 Projection](outputs/08_2050_projection.png)
*Linear regression projections for each council*

---

## Data Source

**UK Local Authority Greenhouse Gas Emissions (2005-2023)**  
Department for Energy Security and Net Zero (DESNZ)  
[Download from GOV.UK](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-national-statistics)

---

## Quick Start

```bash
# Clone
git clone https://github.com/sahimagupta/uk-carbon-emissions-analysis.git
cd uk-carbon-emissions-analysis

# Install dependencies
pip install -r requirements.txt

# Download data from GOV.UK link above, save as data/la_emissions.csv

# Run analysis
python analysis.py
```

All 8 charts will be generated in the `outputs/` folder.

---

## Project Structure

```
uk-carbon-emissions-analysis/
├── analysis.py              # Main analysis script (8 sections)
├── policy_brief.pdf         # One-page executive summary (upload separately)
├── data/
│   └── la_emissions.csv     # Download from GOV.UK
├── outputs/
│   ├── 01_national_trend.png
│   ├── 02_sector_breakdown.png
│   ├── 03_regional_comparison.png
│   ├── 04_best_worst_councils.png
│   ├── 05_per_capita_scatter.png
│   ├── 06_covid_rebound.png
│   ├── 07_transport_deepdive.png
│   ├── 08_2050_projection.png
│   └── 2050_projections.csv
├── requirements.txt
├── LICENSE
└── README.md
```

---

## Tools Used

- **Python 3.8+** — Core language
- **Pandas** — Data manipulation
- **Matplotlib & Seaborn** — Visualisation
- **Scikit-learn** — Linear regression for 2050 projections
- **ReportLab** — PDF generation

---

## Policy Implications

1. **Transport is the barrier** — Rural councils have up to 55% of emissions from transport. EV infrastructure and public transport investment are essential.

2. **One-size-fits-all won't work** — Regional variation requires differentiated support mechanisms.

3. **COVID showed what's possible** — The 8.5% dip suggests remote work policies could sustain reductions.

4. **12.6% need intervention** — 46 councils require targeted policy support to meet 2050 targets.

---

## Related Work

This Python analysis complements my R dashboard on UK renewable energy generation:  
[UK Renewable Energy Dashboard](https://github.com/sahimagupta/uk-renewable-energy)

Together, they examine both sides of the UK decarbonisation challenge — emissions reduction and clean energy growth.

---

## Author

**Sahima Gupta**  
[GitHub](https://github.com/sahimagupta) · [Email](mailto:gupta.sahima@gmail.com)

---

## License

MIT License — see [LICENSE](LICENSE) for details.
