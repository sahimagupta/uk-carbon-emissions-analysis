"""
UK Local Authority Greenhouse Gas Emissions Analysis (2005-2023)
MSc Data Analysis Project

This script analyzes 19 years of UK local authority GHG emissions data
to identify trends, regional variations, and policy implications.

Data Source: UK Government (DESNZ) - GOV.UK
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import numpy as np
import os

# Create outputs folder
os.makedirs('outputs', exist_ok=True)

# Set plotting style
plt.style.use('seaborn-v0_8-whitegrid')
COLORS = ['#1F4E79', '#2E86C1', '#85C1E9', '#D6EAF8', '#1E6B3C', '#27AE60']

# ============================================================================
# LOAD DATA
# ============================================================================
print("Loading data...")
df = pd.read_csv('data/la_emissions.csv')

# Display column names and basic info
print("\nColumn names:")
print(df.columns.tolist())
print(f"\nDataset shape: {df.shape}")
print(f"Years covered: {df['Calendar Year'].min()} - {df['Calendar Year'].max()}")
print(f"Number of Local Authorities: {df['Local Authority'].nunique()}")

# ============================================================================
# SECTION 1: NATIONAL TREND (Line Chart)
# ============================================================================
print("\n" + "="*60)
print("SECTION 1: National Emissions Trend")
print("="*60)

# Aggregate total emissions by year
national = df.groupby('Calendar Year')['Territorial emissions (kt CO2e)'].sum().reset_index()
national.columns = ['Year', 'Total Emissions']

# Calculate percentage reduction
start_emissions = national[national['Year'] == national['Year'].min()]['Total Emissions'].values[0]
end_emissions = national[national['Year'] == national['Year'].max()]['Total Emissions'].values[0]
pct_reduction = round((start_emissions - end_emissions) / start_emissions * 100, 1)

print(f"Total emissions in {national['Year'].min()}: {start_emissions:,.0f} kt CO2e")
print(f"Total emissions in {national['Year'].max()}: {end_emissions:,.0f} kt CO2e")
print(f"Percentage reduction: {pct_reduction}%")

# Create the plot
fig, ax = plt.subplots(figsize=(12, 6))
ax.plot(national['Year'], national['Total Emissions'], 
        color='#1F4E79', linewidth=2.5, marker='o', markersize=4)
ax.fill_between(national['Year'], national['Total Emissions'], 
                alpha=0.1, color='#1F4E79')

ax.set_title('UK Local Authority GHG Emissions 2005-2023', 
             fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Total Emissions (kt CO2e)', fontsize=12)

# Add annotation for reduction
ax.annotate(f'{pct_reduction}% reduction since 2005', 
            xy=(national['Year'].max(), end_emissions),
            xytext=(2015, end_emissions * 1.15),
            fontsize=11, color='#1E6B3C', fontweight='bold',
            arrowprops=dict(arrowstyle='->', color='#1E6B3C', lw=1.5))

# Format y-axis with comma separators
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: format(int(x), ',')))

plt.tight_layout()
plt.savefig('outputs/01_national_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 1 saved: outputs/01_national_trend.png")

# ============================================================================
# SECTION 2: SECTOR BREAKDOWN (Stacked Bar Chart)
# ============================================================================
print("\n" + "="*60)
print("SECTION 2: Emissions by Sector")
print("="*60)

# Aggregate by year and sector
sectors = df.groupby(['Calendar Year', 'LA GHG Sector'])['Territorial emissions (kt CO2e)'].sum().unstack()

print(f"Sectors identified: {sectors.columns.tolist()}")

# Create stacked bar chart
fig, ax = plt.subplots(figsize=(14, 7))
sectors.plot(kind='bar', stacked=True, ax=ax, colormap='tab10', width=0.8)

ax.set_title('UK Emissions by Sector 2005-2023', fontsize=14, fontweight='bold')
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Emissions (kt CO2e)', fontsize=12)
ax.legend(title='Sector', bbox_to_anchor=(1.05, 1), loc='upper left')

# Rotate x-axis labels
plt.xticks(rotation=45, ha='right')

# Format y-axis
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: format(int(x), ',')))

plt.tight_layout()
plt.savefig('outputs/02_sector_breakdown.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 2 saved: outputs/02_sector_breakdown.png")

# ============================================================================
# SECTION 3: REGIONAL COMPARISON (Horizontal Bar Chart)
# ============================================================================
print("\n" + "="*60)
print("SECTION 3: Regional Comparison")
print("="*60)

# Get first and last year in dataset
first_year = df['Calendar Year'].min()
last_year = df['Calendar Year'].max()

# Aggregate by year and region
regional = df.groupby(['Calendar Year', 'Region'])['Territorial emissions (kt CO2e)'].sum().reset_index()

# Get emissions for first and last year by region
reg_first = regional[regional['Calendar Year'] == first_year].set_index('Region')['Territorial emissions (kt CO2e)']
reg_last = regional[regional['Calendar Year'] == last_year].set_index('Region')['Territorial emissions (kt CO2e)']

# Calculate percentage change
comparison = pd.DataFrame({
    str(first_year): reg_first, 
    str(last_year): reg_last
}).dropna()
comparison['change_pct'] = (comparison[str(last_year)] - comparison[str(first_year)]) / comparison[str(first_year)] * 100
comparison = comparison.sort_values('change_pct')

print(f"Regional changes from {first_year} to {last_year}:")
print(comparison['change_pct'].round(1).to_string())

# Create horizontal bar chart
fig, ax = plt.subplots(figsize=(12, 8))
colors = ['#1E6B3C' if x < 0 else '#C55A11' for x in comparison['change_pct']]
bars = ax.barh(comparison.index, comparison['change_pct'], color=colors)

ax.set_title(f'% Change in Emissions by Region {first_year}-{last_year}', 
             fontsize=14, fontweight='bold')
ax.set_xlabel('% Change in Emissions', fontsize=12)
ax.axvline(x=0, color='black', linewidth=0.8)

# Add value labels
for bar, val in zip(bars, comparison['change_pct']):
    ax.text(val + (1 if val >= 0 else -1), bar.get_y() + bar.get_height()/2,
            f'{val:.1f}%', va='center', ha='left' if val >= 0 else 'right', fontsize=10)

plt.tight_layout()
plt.savefig('outputs/03_regional_comparison.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 3 saved: outputs/03_regional_comparison.png")

# ============================================================================
# SECTION 4: BEST AND WORST LOCAL AUTHORITIES
# ============================================================================
print("\n" + "="*60)
print("SECTION 4: Best and Worst Performing Local Authorities")
print("="*60)

# Calculate change for each local authority
la_first = df[df['Calendar Year'] == first_year].groupby('Local Authority')['Territorial emissions (kt CO2e)'].sum()
la_last = df[df['Calendar Year'] == last_year].groupby('Local Authority')['Territorial emissions (kt CO2e)'].sum()
la_change = (la_last - la_first).dropna().sort_values()

# Get top 10 (biggest reductions) and bottom 10 (least improvement/increases)
top10 = la_change.head(10)
bottom10 = la_change.tail(10)

print(f"\nTop 10 - Biggest Reductions (kt CO2e):")
print(top10.round(1).to_string())
print(f"\nBottom 10 - Least Improvement (kt CO2e):")
print(bottom10.round(1).to_string())

# Create side-by-side charts
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 8))

# Top 10 - Best performers (reductions are negative)
ax1.barh(top10.index, top10.values, color='#1E6B3C')
ax1.set_title('Top 10: Biggest Reductions', fontsize=13, fontweight='bold')
ax1.set_xlabel('Change in Emissions (kt CO2e)', fontsize=11)
ax1.axvline(x=0, color='black', linewidth=0.5)

# Bottom 10 - Worst performers
ax2.barh(bottom10.index, bottom10.values, color='#C55A11')
ax2.set_title('Bottom 10: Least Improvement', fontsize=13, fontweight='bold')
ax2.set_xlabel('Change in Emissions (kt CO2e)', fontsize=11)
ax2.axvline(x=0, color='black', linewidth=0.5)

plt.suptitle(f'Best and Worst Performing Local Authorities {first_year}-{last_year}', 
             fontsize=14, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('outputs/04_best_worst_councils.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 4 saved: outputs/04_best_worst_councils.png")

# ============================================================================
# SECTION 5: PER CAPITA EMISSIONS (Scatter Plot)
# ============================================================================
print("\n" + "="*60)
print("SECTION 5: Per Capita Emissions Analysis")
print("="*60)

# The dataset includes population data - using it directly
# Get latest year data with population
latest_data = df[df['Calendar Year'] == last_year].copy()

# Aggregate emissions by Local Authority
la_emissions = latest_data.groupby('Local Authority').agg({
    'Territorial emissions (kt CO2e)': 'sum',
    'Mid-year Population (thousands)': 'first',  # Population is same for each LA
    'Area (km2)': 'first'
}).reset_index()

# Calculate per capita emissions (tonnes per person)
# Population is in thousands, emissions in kt, so: (kt / thousands) = tonnes per person
la_emissions['per_capita'] = la_emissions['Territorial emissions (kt CO2e)'] / la_emissions['Mid-year Population (thousands)']
la_emissions = la_emissions.dropna()

print(f"Per capita emissions calculated for {len(la_emissions)} local authorities")
print(f"Average per capita emissions: {la_emissions['per_capita'].mean():.2f} tonnes CO2e per person")
print(f"Range: {la_emissions['per_capita'].min():.2f} - {la_emissions['per_capita'].max():.2f}")

# Create scatter plot
fig, ax = plt.subplots(figsize=(12, 8))
scatter = ax.scatter(la_emissions['Mid-year Population (thousands)'], 
                     la_emissions['per_capita'],
                     alpha=0.6, color='#1F4E79', s=50, edgecolors='white', linewidth=0.5)

ax.set_title(f'Population vs Per Capita Emissions by Local Authority ({last_year})', 
             fontsize=14, fontweight='bold')
ax.set_xlabel('Population (thousands)', fontsize=12)
ax.set_ylabel('Per Capita Emissions (tonnes CO2e per person)', fontsize=12)

# Add trend line
z = np.polyfit(la_emissions['Mid-year Population (thousands)'], la_emissions['per_capita'], 1)
p = np.poly1d(z)
x_line = np.linspace(la_emissions['Mid-year Population (thousands)'].min(), 
                     la_emissions['Mid-year Population (thousands)'].max(), 100)
ax.plot(x_line, p(x_line), "--", color='#C55A11', alpha=0.8, linewidth=2, label='Trend line')
ax.legend()

plt.tight_layout()
plt.savefig('outputs/05_per_capita_scatter.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 5 saved: outputs/05_per_capita_scatter.png")

# ============================================================================
# SECTION 6: COVID DIP AND REBOUND
# ============================================================================
print("\n" + "="*60)
print("SECTION 6: COVID-19 Impact Analysis")
print("="*60)

# Filter for COVID analysis period
covid_years = national[national['Year'].isin([2018, 2019, 2020, 2021, 2022, 2023])]

print("Emissions during COVID period:")
print(covid_years.to_string(index=False))

# Calculate COVID dip
pre_covid = national[national['Year'] == 2019]['Total Emissions'].values[0]
covid_low = national[national['Year'] == 2020]['Total Emissions'].values[0]
post_covid = national[national['Year'] == 2023]['Total Emissions'].values[0]

covid_dip_pct = round((pre_covid - covid_low) / pre_covid * 100, 1)
rebound_pct = round((post_covid - covid_low) / covid_low * 100, 1)

print(f"\nCOVID-19 Impact:")
print(f"  2019 (Pre-COVID): {pre_covid:,.0f} kt CO2e")
print(f"  2020 (COVID Low): {covid_low:,.0f} kt CO2e")
print(f"  2023 (Post-COVID): {post_covid:,.0f} kt CO2e")
print(f"  COVID dip: {covid_dip_pct}% reduction")
print(f"  Rebound since 2020: {rebound_pct}%")

# Create COVID analysis chart
fig, ax = plt.subplots(figsize=(10, 6))
ax.plot(covid_years['Year'], covid_years['Total Emissions'], 
        color='#1F4E79', linewidth=2.5, marker='o', markersize=10)

# Highlight COVID period
ax.axvspan(2019.5, 2020.5, alpha=0.2, color='red', label='COVID-19 Lockdowns')

# Add annotations
ax.annotate(f'{covid_dip_pct}% drop', 
            xy=(2020, covid_low), 
            xytext=(2020.3, covid_low * 1.05),
            fontsize=11, color='#C55A11', fontweight='bold')

ax.set_title('COVID-19 Emissions Dip and Rebound (2018-2023)', 
             fontsize=14, fontweight='bold')
ax.set_xlabel('Year', fontsize=12)
ax.set_ylabel('Total Emissions (kt CO2e)', fontsize=12)
ax.legend(loc='upper right')

# Format y-axis
ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, p: format(int(x), ',')))

plt.tight_layout()
plt.savefig('outputs/06_covid_rebound.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 6 saved: outputs/06_covid_rebound.png")

# ============================================================================
# SECTION 7: TRANSPORT DEEP DIVE
# ============================================================================
print("\n" + "="*60)
print("SECTION 7: Transport Sector Analysis")
print("="*60)

# Filter transport sector
transport = df[df['LA GHG Sector'].str.contains('Transport', na=False, case=False)]

print(f"Transport sub-sectors found:")
print(transport['LA GHG Sub-sector'].unique())

# Calculate transport as percentage of total for each LA
total_by_la = df.groupby('Local Authority')['Territorial emissions (kt CO2e)'].sum()
transport_by_la = transport.groupby('Local Authority')['Territorial emissions (kt CO2e)'].sum()
transport_pct = (transport_by_la / total_by_la * 100).sort_values(ascending=False)

# Get top 20 most transport-dependent
top20_transport = transport_pct.head(20)

print(f"\nTop 20 Transport-Dependent Local Authorities:")
print(top20_transport.round(1).to_string())

# Average transport dependency
avg_transport_pct = transport_pct.mean()
print(f"\nAverage transport share across all LAs: {avg_transport_pct:.1f}%")

# Create horizontal bar chart
fig, ax = plt.subplots(figsize=(12, 10))
bars = ax.barh(top20_transport.index[::-1], top20_transport.values[::-1], color='#2E86C1')

ax.set_title('Top 20 Most Transport-Dependent Local Authorities', 
             fontsize=14, fontweight='bold')
ax.set_xlabel('Transport as % of Total Emissions', fontsize=12)

# Add average line
ax.axvline(x=avg_transport_pct, color='#C55A11', linestyle='--', linewidth=2, 
           label=f'UK Average ({avg_transport_pct:.1f}%)')
ax.legend(loc='lower right')

# Add value labels
for bar, val in zip(bars, top20_transport.values[::-1]):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2,
            f'{val:.1f}%', va='center', fontsize=9)

plt.tight_layout()
plt.savefig('outputs/07_transport_deepdive.png', dpi=150, bbox_inches='tight')
plt.close()
print("[OK] Chart 7 saved: outputs/07_transport_deepdive.png")

# ============================================================================
# SECTION 8: 2050 NET ZERO PROJECTION (Linear Regression)
# ============================================================================
print("\n" + "="*60)
print("SECTION 8: 2050 Net Zero Trajectory Projection")
print("="*60)

from sklearn.linear_model import LinearRegression

results = []
la_col = 'Local Authority'

for la in df[la_col].unique():
    la_data = df[df[la_col] == la].groupby('Calendar Year')['Territorial emissions (kt CO2e)'].sum().reset_index()
    la_data.columns = ['Year', 'Emissions']
    
    if len(la_data) < 5:
        continue
    
    X = la_data['Year'].values.reshape(-1, 1)
    y = la_data['Emissions'].values
    
    model = LinearRegression().fit(X, y)
    projected_2050 = model.predict([[2050]])[0]
    current = la_data['Emissions'].iloc[-1]
    
    if projected_2050 <= 0:
        status = 'On Track'
    elif projected_2050 < current * 0.3:
        status = 'Needs Acceleration'
    else:
        status = 'Off Track'
    
    results.append({
        'Local Authority': la,
        'Current Emissions': round(current, 2),
        'Projected 2050': round(projected_2050, 2),
        'Status': status
    })

proj_df = pd.DataFrame(results)
status_counts = proj_df['Status'].value_counts()

# Create pie chart
fig, ax = plt.subplots(figsize=(10, 8))
colors_pie = ['#1E6B3C', '#F39C12', '#C55A11']
explode = (0.02, 0.02, 0.05)

wedges, texts, autotexts = ax.pie(
    status_counts.values,
    labels=status_counts.index,
    colors=colors_pie,
    autopct='%1.1f%%',
    startangle=90,
    explode=explode,
    textprops={'fontsize': 13, 'fontweight': 'bold'}
)

# Add title
ax.set_title('UK Local Authorities: 2050 Net Zero Trajectory\nBased on Linear Regression of 2005-2023 Emissions', 
             fontsize=14, fontweight='bold', pad=20)

# Add legend with counts
legend_labels = [f'{status}: {count} councils' for status, count in status_counts.items()]
ax.legend(wedges, legend_labels, loc='lower right', fontsize=11)

plt.tight_layout()
plt.savefig('outputs/08_2050_projection.png', dpi=150, bbox_inches='tight')
plt.close()

# Save projection data
proj_df.to_csv('outputs/2050_projections.csv', index=False)

# Calculate key stats
off_track_pct = round(status_counts.get('Off Track', 0) / status_counts.sum() * 100, 1)
on_track_pct = round(status_counts.get('On Track', 0) / status_counts.sum() * 100, 1)
needs_accel_pct = round(status_counts.get('Needs Acceleration', 0) / status_counts.sum() * 100, 1)

print(f"[OK] Chart 8 saved: outputs/08_2050_projection.png")
print(f"[OK] Data saved: outputs/2050_projections.csv")
print(f"\n2050 NET ZERO TRAJECTORY RESULTS:")
print(f"   - On Track: {on_track_pct}% ({status_counts.get('On Track', 0)} councils)")
print(f"   - Needs Acceleration: {needs_accel_pct}% ({status_counts.get('Needs Acceleration', 0)} councils)")
print(f"   - Off Track: {off_track_pct}% ({status_counts.get('Off Track', 0)} councils)")

# ============================================================================
# SUMMARY STATISTICS
# ============================================================================
print("\n" + "="*60)
print("ANALYSIS COMPLETE - KEY FINDINGS SUMMARY")
print("="*60)

print(f"""
============================================================
UK LOCAL AUTHORITY GHG EMISSIONS ANALYSIS - SUMMARY
============================================================

OVERALL TREND:
   - {pct_reduction}% reduction in emissions from {first_year} to {last_year}
   - Covering {df['Local Authority'].nunique()} local authorities

SECTORS:
   - {len(df['LA GHG Sector'].unique())} major sectors analyzed
   - Sectors: {', '.join(df['LA GHG Sector'].unique())}

REGIONAL VARIATION:
   - Best performing region: {comparison['change_pct'].idxmin()} ({comparison['change_pct'].min():.1f}%)
   - Worst performing region: {comparison['change_pct'].idxmax()} ({comparison['change_pct'].max():.1f}%)

COVID-19 IMPACT:
   - {covid_dip_pct}% emissions drop in 2020
   - Partial rebound of {rebound_pct}% by 2023

TRANSPORT:
   - Average transport share: {avg_transport_pct:.1f}% of total emissions
   - Most transport-dependent: {top20_transport.index[0]} ({top20_transport.values[0]:.1f}%)

All charts saved to 'outputs/' folder
""")
