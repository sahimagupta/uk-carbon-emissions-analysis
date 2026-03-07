# UK Local Authority Greenhouse Gas Emissions Analysis (2005-2023)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Data Source](https://img.shields.io/badge/Data-GOV.UK-red.svg)](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-national-statistics)
[![Analysis](https://img.shields.io/badge/Analysis-Complete-brightgreen.svg)]()

## Overview

This project provides a comprehensive analysis of **19 years of greenhouse gas (GHG) emissions data** across **364 UK local authorities** to assess decarbonisation progress and inform policy decisions for achieving the UK's legally binding **Net Zero 2050** target.

The UK Climate Change Act commits the nation to achieving net zero emissions by 2050. However, progress across local authorities has been highly uneven. This analysis examines which councils are leading decarbonisation efforts, which are lagging behind, and what structural factors—particularly transport dependency—explain the performance gap.

![National Emissions Trend](outputs/01_national_trend.png)

---

## Research Questions

This analysis addresses the following research questions:

### Primary Research Questions

| # | Research Question | Section |
|---|-------------------|---------|
| RQ1 | What is the overall trajectory of UK local authority GHG emissions from 2005 to 2023, and what percentage reduction has been achieved? | Section 1 |
| RQ2 | Which sectors (Transport, Domestic, Industry, Commercial, Agriculture, etc.) contribute most to emissions, and how have sectoral contributions changed over time? | Section 2 |
| RQ3 | Which UK regions have achieved the greatest emissions reductions, and what regional factors correlate with success or failure? | Section 3 |
| RQ4 | Which individual local authorities are the best and worst performers, and what distinguishes them? | Section 4 |

### Secondary Research Questions

| # | Research Question | Section |
|---|-------------------|---------|
| RQ5 | How does per capita emissions vary across local authorities, and is there a relationship between population density and emissions intensity? | Section 5 |
| RQ6 | What was the magnitude of the COVID-19 emissions dip in 2020, and to what extent have emissions rebounded? | Section 6 |
| RQ7 | Which local authorities are most dependent on transport emissions, and what are the policy implications? | Section 7 |

---

## Key Findings

Analysis of **559,215 data points** reveals significant insights:

| Metric | Finding |
|--------|---------|
| **Overall Reduction** | **45.8%** decrease in territorial emissions (2005-2023) |
| **Local Authorities** | 364 councils analyzed across UK |
| **Sectors** | 8 major sectors (Agriculture, Commercial, Domestic, Industry, LULUCF, Public Sector, Transport, Waste) |
| **COVID-19 Impact** | **8.5%** emissions drop in 2020 |
| **Transport Share** | Average 27.4% of total emissions |
| **Most Transport-Dependent** | Argyll and Bute (55.4% transport emissions) |

### Sector Breakdown
![Sector Breakdown](outputs/02_sector_breakdown.png)

### Regional Performance
![Regional Comparison](outputs/03_regional_comparison.png)

### Best and Worst Performing Councils
![Best and Worst Councils](outputs/04_best_worst_councils.png)

### Per Capita Analysis
![Per Capita Emissions](outputs/05_per_capita_scatter.png)

### COVID-19 Impact
![COVID Impact](outputs/06_covid_rebound.png)

### Transport Dependency
![Transport Deep Dive](outputs/07_transport_deepdive.png)

### 2050 Net Zero Projection (Linear Regression)
![2050 Projection](outputs/08_2050_projection.png)

**Key Finding:** Using linear regression on each of the 364 local authorities:
- **72.3%** (263 councils) are **On Track** for net zero
- **15.1%** (55 councils) **Need Acceleration**
- **12.6%** (46 councils) are **Off Track**

📄 **[Policy Brief PDF](policy_brief.pdf)** - One-page executive summary

---

## Project Structure

```
uk-carbon-emissions-analysis/
│
├── data/                          # Data folder (download separately)
│   └── la_emissions.csv           # UK LA GHG emissions dataset
│
├── outputs/                       # Generated visualizations
│   ├── 01_national_trend.png      # National emissions trend line
│   ├── 02_sector_breakdown.png    # Stacked bar by sector
│   ├── 03_regional_comparison.png # Regional % change comparison
│   ├── 04_best_worst_councils.png # Top/bottom performing LAs
│   ├── 05_per_capita_scatter.png  # Population vs emissions scatter
│   ├── 06_covid_rebound.png       # COVID dip and recovery
│   ├── 07_transport_deepdive.png  # Transport dependency analysis
│   ├── 08_2050_projection.png     # Net Zero trajectory pie chart
│   └── 2050_projections.csv       # Projection data for all councils
│
├── analysis.py                    # Main Python analysis script
├── policy_brief.pdf               # One-page policy brief
├── create_policy_brief.py         # PDF generation script
├── README.md                      # Project documentation
├── requirements.txt               # Python dependencies
├── LICENSE                        # MIT License
└── .gitignore                     # Git ignore rules
```

---

## Data Source

| Attribute | Details |
|-----------|---------|
| **Dataset** | UK Local Authority Greenhouse Gas Emissions (2005-2023) |
| **Publisher** | Department for Energy Security and Net Zero (DESNZ) |
| **Source** | [GOV.UK National Statistics](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-national-statistics) |
| **Records** | 559,215 observations |
| **Coverage** | 364 Local Authorities, 19 Years |

### Key Variables

| Variable | Description |
|----------|-------------|
| `Calendar Year` | Year of measurement (2005-2023) |
| `Local Authority` | Name of local authority |
| `Region` | UK geographical region |
| `LA GHG Sector` | Emission sector category |
| `LA GHG Sub-sector` | Detailed sub-sector classification |
| `Territorial emissions (kt CO2e)` | Emissions in kilotonnes CO2 equivalent |
| `Mid-year Population (thousands)` | Population estimate |
| `Area (km2)` | Geographic area of local authority |

---

## Installation & Usage

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Quick Start

1. **Clone the repository:**
```bash
git clone https://github.com/sahimagupta/uk-carbon-emissions-analysis.git
cd uk-carbon-emissions-analysis
```

2. **Install dependencies:**
```bash
pip install -r requirements.txt
```

3. **Download the data:**
   - Visit [GOV.UK Statistics](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-national-statistics)
   - Download the CSV dataset (2005-2023)
   - Save as `data/la_emissions.csv`

4. **Run the analysis:**
```bash
python analysis.py
```

All visualizations will be generated in the `outputs/` folder.

---

## Methodology

### Data Processing
- Loaded raw CSV data using Pandas
- Aggregated emissions by year, region, sector, and local authority
- Calculated percentage changes and per capita metrics

### Visualization Techniques
- **Line Charts**: Temporal trends with annotations
- **Stacked Bar Charts**: Sectoral decomposition
- **Horizontal Bar Charts**: Regional and LA comparisons
- **Scatter Plots**: Population-emissions relationships

### Statistical Analysis
- Percentage reduction calculations
- Year-over-year comparisons
- COVID-19 impact quantification
- Transport dependency ratios

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python 3.x | Core programming language |
| Pandas | Data manipulation and analysis |
| Matplotlib | Static data visualizations |
| Seaborn | Statistical graphics styling |
| NumPy | Numerical computations |

---

## Policy Implications

The findings highlight several key policy considerations:

1. **Transport Challenge**: Rural and suburban authorities show disproportionately high transport emissions (up to 55%), suggesting targeted EV infrastructure and public transport investments are needed.

2. **Regional Disparities**: Significant variation in decarbonisation progress indicates the need for differentiated support mechanisms for lagging regions.

3. **COVID Recovery**: The partial rebound from COVID-19 lows suggests structural changes in work patterns may offer opportunities for sustained emissions reductions.

4. **Sectoral Focus**: With 8 distinct sectors contributing differently across authorities, one-size-fits-all policies are unlikely to be effective.

---

## Future Work

- **Section 8**: 2050 Net Zero trajectory projections using linear regression
- Interactive dashboard using Plotly/Dash
- Machine learning classification of at-risk authorities
- Integration with renewable energy generation data

---

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Author

**Sahima Gupta**  
MSc Student

[![GitHub](https://img.shields.io/badge/GitHub-sahimagupta-black?logo=github)](https://github.com/sahimagupta)

---

## Acknowledgments

- UK Department for Energy Security and Net Zero (DESNZ) for publishing open emissions data
- GOV.UK for maintaining accessible national statistics
- The open-source Python community for excellent data analysis tools

---

## Citation

If you use this analysis in your work, please cite:

```
Gupta, S. (2026). UK Local Authority Greenhouse Gas Emissions Analysis (2005-2023). 
GitHub Repository. https://github.com/sahimagupta/uk-carbon-emissions-analysis
```
