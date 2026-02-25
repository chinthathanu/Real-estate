# ============================================
# EXPLORATORY DATA ANALYSIS (EDA)
# Real Estate Housing Dataset
# ============================================

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')

# Set style for better visualizations
plt.style.use('seaborn-v0_8-whitegrid')
sns.set_palette("husl")

# ----------------------------
# 1. Load Data
# ----------------------------
print("=" * 60)
print("LOADING DATA...")
print("=" * 60)

df = pd.read_csv("india_housing_prices.csv")
print(f"Dataset Shape: {df.shape}")
print(f"Total Records: {len(df):,}")
print(f"\nColumn Names:\n{df.columns.tolist()}")
print(f"\nData Types:\n{df.dtypes}")
print(f"\nMissing Values:\n{df.isnull().sum()}")
print(f"\nBasic Statistics:\n{df.describe()}")

# ============================================
# SECTION 1: PRICE & SIZE ANALYSIS (Q1-Q5)
# ============================================
print("\n" + "=" * 60)
print("SECTION 1: PRICE & SIZE ANALYSIS")
print("=" * 60)

# Q1: Distribution of Property Prices
print("\n--- Q1: Distribution of Property Prices ---")
print(f"Price Range: ₹{df['Price_in_Lakhs'].min():.2f}L - ₹{df['Price_in_Lakhs'].max():.2f}L")
print(f"Mean Price: ₹{df['Price_in_Lakhs'].mean():.2f}L")
print(f"Median Price: ₹{df['Price_in_Lakhs'].median():.2f}L")
print(f"Std Dev: ₹{df['Price_in_Lakhs'].std():.2f}L")

fig, ax = plt.subplots(figsize=(12, 5))
ax.hist(df['Price_in_Lakhs'], bins=50, color='steelblue', edgecolor='black', alpha=0.7)
ax.axvline(df['Price_in_Lakhs'].mean(), color='red', linestyle='--', label=f'Mean: ₹{df["Price_in_Lakhs"].mean():.2f}L')
ax.axvline(df['Price_in_Lakhs'].median(), color='green', linestyle='--', label=f'Median: ₹{df["Price_in_Lakhs"].median():.2f}L')
ax.set_xlabel('Price (Lakhs)', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.set_title('Q1: Distribution of Property Prices', fontsize=14, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig('Q1_price_distribution.png', dpi=150)
plt.close()
print("Saved: Q1_price_distribution.png")

# Q2: Distribution of Property Sizes
print("\n--- Q2: Distribution of Property Sizes ---")
print(f"Size Range: {df['Size_in_SqFt'].min()} - {df['Size_in_SqFt'].max()} SqFt")
print(f"Mean Size: {df['Size_in_SqFt'].mean():.2f} SqFt")
print(f"Median Size: {df['Size_in_SqFt'].median():.2f} SqFt")
print(f"Std Dev: {df['Size_in_SqFt'].std():.2f} SqFt")

fig, ax = plt.subplots(figsize=(12, 5))
ax.hist(df['Size_in_SqFt'], bins=50, color='coral', edgecolor='black', alpha=0.7)
ax.axvline(df['Size_in_SqFt'].mean(), color='red', linestyle='--', label=f'Mean: {df["Size_in_SqFt"].mean():.0f} SqFt')
ax.axvline(df['Size_in_SqFt'].median(), color='green', linestyle='--', label=f'Median: {df["Size_in_SqFt"].median():.0f} SqFt')
ax.set_xlabel('Size (SqFt)', fontsize=12)
ax.set_ylabel('Frequency', fontsize=12)
ax.set_title('Q2: Distribution of Property Sizes', fontsize=14, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig('Q2_size_distribution.png', dpi=150)
plt.close()
print("Saved: Q2_size_distribution.png")

# Q3: Price per SqFt by Property Type
print("\n--- Q3: Price per SqFt by Property Type ---")
pps_by_type = df.groupby('Property_Type')['Price_per_SqFt'].agg(['mean', 'median', 'std', 'count'])
print(pps_by_type.sort_values('mean', ascending=False))

fig, ax = plt.subplots(figsize=(10, 6))
property_types = df.groupby('Property_Type')['Price_per_SqFt'].median().sort_values(ascending=True)
colors = plt.cm.viridis(np.linspace(0, 1, len(property_types)))
bars = ax.barh(property_types.index, property_types.values, color=colors)
ax.set_xlabel('Median Price per SqFt (₹)', fontsize=12)
ax.set_title('Q3: Median Price per SqFt by Property Type', fontsize=14, fontweight='bold')
for bar, val in zip(bars, property_types.values):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, f'₹{val:.2f}', va='center')
plt.tight_layout()
plt.savefig('Q3_pps_by_property_type.png', dpi=150)
plt.close()
print("Saved: Q3_pps_by_property_type.png")

# Q4: Relationship between Size and Price
print("\n--- Q4: Relationship between Property Size and Price ---")
correlation = df['Size_in_SqFt'].corr(df['Price_in_Lakhs'])
print(f"Correlation between Size and Price: {correlation:.4f}")

# Sample for visualization (full data is too large)
sample_df = df.sample(10000, random_state=42)

fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(sample_df['Size_in_SqFt'], sample_df['Price_in_Lakhs'], alpha=0.3, s=10, c='steelblue')
z = np.polyfit(sample_df['Size_in_SqFt'], sample_df['Price_in_Lakhs'], 1)
p = np.poly1d(z)
x_line = np.linspace(sample_df['Size_in_SqFt'].min(), sample_df['Size_in_SqFt'].max(), 100)
ax.plot(x_line, p(x_line), "r--", linewidth=2, label=f'Trend Line (r={correlation:.3f})')
ax.set_xlabel('Size (SqFt)', fontsize=12)
ax.set_ylabel('Price (Lakhs)', fontsize=12)
ax.set_title(f'Q4: Size vs Price Relationship (Correlation: {correlation:.3f})', fontsize=14, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig('Q4_size_vs_price.png', dpi=150)
plt.close()
print("Saved: Q4_size_vs_price.png")

# Q5: Outliers in Price per SqFt and Property Size
print("\n--- Q5: Outliers Analysis ---")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Price per SqFt outliers
q1_pps = df['Price_per_SqFt'].quantile(0.25)
q3_pps = df['Price_per_SqFt'].quantile(0.75)
iqr_pps = q3_pps - q1_pps
lower_pps = q1_pps - 1.5 * iqr_pps
upper_pps = q3_pps + 1.5 * iqr_pps
outliers_pps = df[(df['Price_per_SqFt'] < lower_pps) | (df['Price_per_SqFt'] > upper_pps)]
print(f"Price per SqFt - Lower: ₹{lower_pps:.2f}, Upper: ₹{upper_pps:.2f}")
print(f"Outliers in Price per SqFt: {len(outliers_pps):,} ({len(outliers_pps)/len(df)*100:.2f}%)")

axes[0].boxplot(df['Price_per_SqFt'], vert=True)
axes[0].set_ylabel('Price per SqFt (₹)', fontsize=12)
axes[0].set_title('Q5a: Outliers in Price per SqFt', fontsize=14, fontweight='bold')

# Size outliers
q1_size = df['Size_in_SqFt'].quantile(0.25)
q3_size = df['Size_in_SqFt'].quantile(0.75)
iqr_size = q3_size - q1_size
lower_size = q1_size - 1.5 * iqr_size
upper_size = q3_size + 1.5 * iqr_size
outliers_size = df[(df['Size_in_SqFt'] < lower_size) | (df['Size_in_SqFt'] > upper_size)]
print(f"Size - Lower: {lower_size:.0f} SqFt, Upper: {upper_size:.0f} SqFt")
print(f"Outliers in Size: {len(outliers_size):,} ({len(outliers_size)/len(df)*100:.2f}%)")

axes[1].boxplot(df['Size_in_SqFt'], vert=True)
axes[1].set_ylabel('Size (SqFt)', fontsize=12)
axes[1].set_title('Q5b: Outliers in Property Size', fontsize=14, fontweight='bold')

plt.tight_layout()
plt.savefig('Q5_outliers.png', dpi=150)
plt.close()
print("Saved: Q5_outliers.png")

# ============================================
# SECTION 2: LOCATION-BASED ANALYSIS (Q6-Q10)
# ============================================
print("\n" + "=" * 60)
print("SECTION 2: LOCATION-BASED ANALYSIS")
print("=" * 60)

# Q6: Average Price per SqFt by State
print("\n--- Q6: Average Price per SqFt by State ---")
pps_by_state = df.groupby('State')['Price_per_SqFt'].agg(['mean', 'median', 'count']).sort_values('mean', ascending=False)
print(pps_by_state.head(10))

fig, ax = plt.subplots(figsize=(12, 8))
top_states = pps_by_state.head(15)
colors = plt.cm.RdYlGn(np.linspace(0.2, 0.8, len(top_states)))[::-1]
bars = ax.barh(top_states.index, top_states['mean'], color=colors)
ax.set_xlabel('Average Price per SqFt (₹)', fontsize=12)
ax.set_title('Q6: Average Price per SqFt by State (Top 15)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
for bar, val in zip(bars, top_states['mean']):
    ax.text(val + 0.5, bar.get_y() + bar.get_height()/2, f'₹{val:.2f}', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('Q6_pps_by_state.png', dpi=150)
plt.close()
print("Saved: Q6_pps_by_state.png")

# Q7: Average Property Price by City
print("\n--- Q7: Average Property Price by City ---")
price_by_city = df.groupby('City')['Price_in_Lakhs'].agg(['mean', 'median', 'count']).sort_values('mean', ascending=False)
print(price_by_city.head(15))

fig, ax = plt.subplots(figsize=(12, 8))
top_cities = price_by_city.head(20)
colors = plt.cm.coolwarm(np.linspace(0.2, 0.8, len(top_cities)))[::-1]
bars = ax.barh(top_cities.index, top_cities['mean'], color=colors)
ax.set_xlabel('Average Price (Lakhs)', fontsize=12)
ax.set_title('Q7: Average Property Price by City (Top 20)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
for bar, val in zip(bars, top_cities['mean']):
    ax.text(val + 1, bar.get_y() + bar.get_height()/2, f'₹{val:.1f}L', va='center', fontsize=9)
plt.tight_layout()
plt.savefig('Q7_price_by_city.png', dpi=150)
plt.close()
print("Saved: Q7_price_by_city.png")

# Q8: Median Age of Properties by Locality
print("\n--- Q8: Median Age of Properties by Locality ---")
age_by_locality = df.groupby('Locality')['Age_of_Property'].median().sort_values(ascending=False)
print(f"Total Localities: {len(age_by_locality)}")
print(f"Average Median Age: {age_by_locality.mean():.1f} years")
print(f"Oldest Localities (by median age):")
print(age_by_locality.head(10))

fig, ax = plt.subplots(figsize=(12, 6))
top_localities = age_by_locality.head(20)
colors = plt.cm.Oranges(np.linspace(0.3, 0.9, len(top_localities)))
ax.barh(top_localities.index, top_localities.values, color=colors)
ax.set_xlabel('Median Age (Years)', fontsize=12)
ax.set_title('Q8: Median Age of Properties by Locality (Top 20)', fontsize=14, fontweight='bold')
ax.invert_yaxis()
plt.tight_layout()
plt.savefig('Q8_age_by_locality.png', dpi=150)
plt.close()
print("Saved: Q8_age_by_locality.png")

# Q9: BHK Distribution across Cities
print("\n--- Q9: BHK Distribution across Cities ---")
bhk_city = pd.crosstab(df['City'], df['BHK'], normalize='index') * 100
print("BHK Distribution (%):")
print(bhk_city.head(10))

fig, ax = plt.subplots(figsize=(14, 8))
top_cities_bhk = df['City'].value_counts().head(15).index
bhk_city_top = pd.crosstab(df[df['City'].isin(top_cities_bhk)]['City'], 
                           df[df['City'].isin(top_cities_bhk)]['BHK'])
bhk_city_top.plot(kind='bar', stacked=True, ax=ax, colormap='Set2')
ax.set_xlabel('City', fontsize=12)
ax.set_ylabel('Number of Properties', fontsize=12)
ax.set_title('Q9: BHK Distribution across Top 15 Cities', fontsize=14, fontweight='bold')
ax.legend(title='BHK', bbox_to_anchor=(1.02, 1), loc='upper left')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('Q9_bhk_by_city.png', dpi=150)
plt.close()
print("Saved: Q9_bhk_by_city.png")

# Q10: Price Trends for Top 5 Most Expensive Localities
print("\n--- Q10: Price Trends for Top 5 Most Expensive Localities ---")
top_localities_price = df.groupby('Locality')['Price_in_Lakhs'].mean().sort_values(ascending=False).head(5).index
print(f"Top 5 Expensive Localities: {list(top_localities_price)}")

# Create price trend by year for these localities
price_trend = df[df['Locality'].isin(top_localities_price)].groupby(['Locality', 'Year_Built'])['Price_in_Lakhs'].mean().reset_index()

fig, ax = plt.subplots(figsize=(12, 6))
for locality in top_localities_price:
    locality_data = price_trend[price_trend['Locality'] == locality].sort_values('Year_Built')
    ax.plot(locality_data['Year_Built'], locality_data['Price_in_Lakhs'], marker='o', label=locality, linewidth=2)

ax.set_xlabel('Year Built', fontsize=12)
ax.set_ylabel('Average Price (Lakhs)', fontsize=12)
ax.set_title('Q10: Price Trends for Top 5 Most Expensive Localities', fontsize=14, fontweight='bold')
ax.legend(title='Locality', bbox_to_anchor=(1.02, 1), loc='upper left')
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('Q10_price_trends.png', dpi=150)
plt.close()
print("Saved: Q10_price_trends.png")

# ============================================
# SECTION 3: FEATURE RELATIONSHIP & CORRELATION (Q11-Q15)
# ============================================
print("\n" + "=" * 60)
print("SECTION 3: FEATURE RELATIONSHIP & CORRELATION")
print("=" * 60)

# Q11: Correlation between Numeric Features
print("\n--- Q11: Correlation between Numeric Features ---")
numeric_cols = ['BHK', 'Size_in_SqFt', 'Price_in_Lakhs', 'Price_per_SqFt', 
                'Age_of_Property', 'Year_Built', 'Nearby_Schools', 'Nearby_Hospitals',
                'Floor_No', 'Total_Floors']
correlation_matrix = df[numeric_cols].corr()
print("Correlation Matrix:")
print(correlation_matrix.round(3))

fig, ax = plt.subplots(figsize=(12, 10))
mask = np.triu(np.ones_like(correlation_matrix, dtype=bool))
sns.heatmap(correlation_matrix, mask=mask, annot=True, cmap='coolwarm', 
            center=0, fmt='.2f', ax=ax, square=True, linewidths=0.5)
ax.set_title('Q11: Correlation Heatmap of Numeric Features', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('Q11_correlation_heatmap.png', dpi=150)
plt.close()
print("Saved: Q11_correlation_heatmap.png")

# Q12: Nearby Schools vs Price per SqFt
print("\n--- Q12: Nearby Schools vs Price per SqFt ---")
schools_pps = df.groupby('Nearby_Schools')['Price_per_SqFt'].agg(['mean', 'median', 'count'])
print(schools_pps)

fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(df['Nearby_Schools'], df['Price_per_SqFt'], alpha=0.2, s=10, c='green')
z = np.polyfit(df['Nearby_Schools'], df['Price_per_SqFt'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['Nearby_Schools'].min(), df['Nearby_Schools'].max(), 100)
ax.plot(x_line, p(x_line), "r--", linewidth=2, label='Trend Line')
ax.set_xlabel('Nearby Schools (Count)', fontsize=12)
ax.set_ylabel('Price per SqFt (₹)', fontsize=12)
corr_schools = df['Nearby_Schools'].corr(df['Price_per_SqFt'])
ax.set_title(f'Q12: Nearby Schools vs Price per SqFt (Correlation: {corr_schools:.3f})', fontsize=14, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig('Q12_schools_vs_pps.png', dpi=150)
plt.close()
print(f"Correlation: {corr_schools:.4f}")
print("Saved: Q12_schools_vs_pps.png")

# Q13: Nearby Hospitals vs Price per SqFt
print("\n--- Q13: Nearby Hospitals vs Price per SqFt ---")
hospitals_pps = df.groupby('Nearby_Hospitals')['Price_per_SqFt'].agg(['mean', 'median', 'count'])
print(hospitals_pps)

fig, ax = plt.subplots(figsize=(10, 6))
ax.scatter(df['Nearby_Hospitals'], df['Price_per_SqFt'], alpha=0.2, s=10, c='red')
z = np.polyfit(df['Nearby_Hospitals'], df['Price_per_SqFt'], 1)
p = np.poly1d(z)
x_line = np.linspace(df['Nearby_Hospitals'].min(), df['Nearby_Hospitals'].max(), 100)
ax.plot(x_line, p(x_line), "b--", linewidth=2, label='Trend Line')
ax.set_xlabel('Nearby Hospitals (Count)', fontsize=12)
ax.set_ylabel('Price per SqFt (₹)', fontsize=12)
corr_hospitals = df['Nearby_Hospitals'].corr(df['Price_per_SqFt'])
ax.set_title(f'Q13: Nearby Hospitals vs Price per SqFt (Correlation: {corr_hospitals:.3f})', fontsize=14, fontweight='bold')
ax.legend()
plt.tight_layout()
plt.savefig('Q13_hospitals_vs_pps.png', dpi=150)
plt.close()
print(f"Correlation: {corr_hospitals:.4f}")
print("Saved: Q13_hospitals_vs_pps.png")

# Q14: Price by Furnished Status
print("\n--- Q14: Price by Furnished Status ---")
price_by_furnished = df.groupby('Furnished_Status')['Price_in_Lakhs'].agg(['mean', 'median', 'count', 'std'])
print(price_by_furnished.sort_values('mean', ascending=False))

fig, ax = plt.subplots(figsize=(10, 6))
furnished_order = df.groupby('Furnished_Status')['Price_in_Lakhs'].median().sort_values(ascending=False).index
colors = ['#2ecc71', '#f39c12', '#e74c3c']
bp = ax.boxplot([df[df['Furnished_Status'] == status]['Price_in_Lakhs'] for status in furnished_order],
                labels=furnished_order, patch_artist=True)
for patch, color in zip(bp['boxes'], colors):
    patch.set_facecolor(color)
ax.set_xlabel('Furnished Status', fontsize=12)
ax.set_ylabel('Price (Lakhs)', fontsize=12)
ax.set_title('Q14: Price Distribution by Furnished Status', fontsize=14, fontweight='bold')
plt.tight_layout()
plt.savefig('Q14_price_by_furnished.png', dpi=150)
plt.close()
print("Saved: Q14_price_by_furnished.png")

# Q15: Price per SqFt by Property Facing Direction
print("\n--- Q15: Price per SqFt by Facing Direction ---")
price_by_facing = df.groupby('Facing')['Price_per_SqFt'].agg(['mean', 'median', 'count']).sort_values('median', ascending=False)
print(price_by_facing)

fig, ax = plt.subplots(figsize=(10, 6))
facing_order = price_by_facing.index.tolist()
colors = plt.cm.Spectral(np.linspace(0, 1, len(facing_order)))
bars = ax.bar(facing_order, price_by_facing['median'], color=colors)
ax.set_xlabel('Facing Direction', fontsize=12)
ax.set_ylabel('Median Price per SqFt (₹)', fontsize=12)
ax.set_title('Q15: Price per SqFt by Facing Direction', fontsize=14, fontweight='bold')
for bar, val in zip(bars, price_by_facing['median']):
    ax.text(bar.get_x() + bar.get_width()/2, val + 0.5, f'₹{val:.2f}', ha='center', fontsize=9)
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('Q15_pps_by_facing.png', dpi=150)
plt.close()
print("Saved: Q15_pps_by_facing.png")

# ============================================
# SECTION 4: INVESTMENT/AMENITIES/OWNERSHIP (Q16-Q20)
# ============================================
print("\n" + "=" * 60)
print("SECTION 4: INVESTMENT / AMENITIES / OWNERSHIP ANALYSIS")
print("=" * 60)

# Q16: Properties by Owner Type
print("\n--- Q16: Properties by Owner Type ---")
owner_counts = df['Owner_Type'].value_counts()
print(owner_counts)
print(f"\nPercentage Distribution:")
print((owner_counts / len(df) * 100).round(2))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Pie chart
colors = ['#3498db', '#e74c3c', '#2ecc71']
axes[0].pie(owner_counts, labels=owner_counts.index, autopct='%1.1f%%', 
            colors=colors, explode=[0.02]*len(owner_counts), startangle=90)
axes[0].set_title('Q16a: Properties by Owner Type', fontsize=14, fontweight='bold')

# Bar chart
bars = axes[1].bar(owner_counts.index, owner_counts.values, color=colors)
axes[1].set_xlabel('Owner Type', fontsize=12)
axes[1].set_ylabel('Number of Properties', fontsize=12)
axes[1].set_title('Q16b: Properties by Owner Type', fontsize=14, fontweight='bold')
for bar, val in zip(bars, owner_counts.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 500, f'{val:,}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('Q16_owner_type.png', dpi=150)
plt.close()
print("Saved: Q16_owner_type.png")

# Q17: Properties by Availability Status
print("\n--- Q17: Properties by Availability Status ---")
availability_counts = df['Availability_Status'].value_counts()
print(availability_counts)
print(f"\nPercentage Distribution:")
print((availability_counts / len(df) * 100).round(2))

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Pie chart
colors = ['#9b59b6', '#f1c40f', '#1abc9c']
axes[0].pie(availability_counts, labels=availability_counts.index, autopct='%1.1f%%',
            colors=colors, explode=[0.02]*len(availability_counts), startangle=90)
axes[0].set_title('Q17a: Properties by Availability Status', fontsize=14, fontweight='bold')

# Bar chart
bars = axes[1].bar(availability_counts.index, availability_counts.values, color=colors)
axes[1].set_xlabel('Availability Status', fontsize=12)
axes[1].set_ylabel('Number of Properties', fontsize=12)
axes[1].set_title('Q17b: Properties by Availability Status', fontsize=14, fontweight='bold')
for bar, val in zip(bars, availability_counts.values):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 500, f'{val:,}', ha='center', fontsize=10)

plt.tight_layout()
plt.savefig('Q17_availability.png', dpi=150)
plt.close()
print("Saved: Q17_availability.png")

# Q18: Parking Space Effect on Property Price
print("\n--- Q18: Parking Space Effect on Property Price ---")
df['Parking_Space_Binary'] = df['Parking_Space'].map({'Yes': 1, 'No': 0})
price_by_parking = df.groupby('Parking_Space_Binary')['Price_in_Lakhs'].agg(['mean', 'median', 'count'])
price_by_parking.index = ['No Parking', 'Has Parking']
print(price_by_parking)

pps_by_parking = df.groupby('Parking_Space_Binary')['Price_per_SqFt'].agg(['mean', 'median'])
pps_by_parking.index = ['No Parking', 'Has Parking']
print("\nPrice per SqFt by Parking:")
print(pps_by_parking)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Price by parking
colors = ['#e74c3c', '#2ecc71']
bp1 = axes[0].boxplot([df[df['Parking_Space_Binary'] == 0]['Price_in_Lakhs'],
                       df[df['Parking_Space_Binary'] == 1]['Price_in_Lakhs']],
                      labels=['No Parking', 'Has Parking'], patch_artist=True)
for patch, color in zip(bp1['boxes'], colors):
    patch.set_facecolor(color)
axes[0].set_xlabel('Parking Space', fontsize=12)
axes[0].set_ylabel('Price (Lakhs)', fontsize=12)
axes[0].set_title('Q18a: Price Distribution by Parking Space', fontsize=14, fontweight='bold')

# Price per SqFt by parking
bars = axes[1].bar(['No Parking', 'Has Parking'], pps_by_parking['median'], color=colors)
axes[1].set_xlabel('Parking Space', fontsize=12)
axes[1].set_ylabel('Median Price per SqFt (₹)', fontsize=12)
axes[1].set_title('Q18b: Median Price per SqFt by Parking Space', fontsize=14, fontweight='bold')
for bar, val in zip(bars, pps_by_parking['median']):
    axes[1].text(bar.get_x() + bar.get_width()/2, val + 0.5, f'₹{val:.2f}', ha='center', fontsize=11)

plt.tight_layout()
plt.savefig('Q18_parking_effect.png', dpi=150)
plt.close()
print("Saved: Q18_parking_effect.png")

# Q19: Amenities Effect on Price per SqFt
print("\n--- Q19: Amenities Effect on Price per SqFt ---")

# Count number of amenities per property
df['Amenities_Count'] = df['Amenities'].fillna('').apply(lambda x: len(x.split(',')) if x else 0)

amenities_pps = df.groupby('Amenities_Count')['Price_per_SqFt'].agg(['mean', 'median', 'count'])
print("Price per SqFt by Amenities Count:")
print(amenities_pps)

# Analyze by specific amenities
amenity_list = ['Pool', 'Gym', 'Garden', 'Clubhouse', 'Playground']
for amenity in amenity_list:
    df[f'Has_{amenity}'] = df['Amenities'].fillna('').str.contains(amenity, case=False).astype(int)
    has_amenity = df[df[f'Has_{amenity}'] == 1]['Price_per_SqFt'].mean()
    no_amenity = df[df[f'Has_{amenity}'] == 0]['Price_per_SqFt'].mean()
    print(f"{amenity}: With = ₹{has_amenity:.2f}/sqft, Without = ₹{no_amenity:.2f}/sqft")

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Price per SqFt by amenities count
axes[0].plot(amenities_pps.index, amenities_pps['median'], marker='o', linewidth=2, color='steelblue')
axes[0].fill_between(amenities_pps.index, amenities_pps['median'], alpha=0.3)
axes[0].set_xlabel('Number of Amenities', fontsize=12)
axes[0].set_ylabel('Median Price per SqFt (₹)', fontsize=12)
axes[0].set_title('Q19a: Price per SqFt by Amenities Count', fontsize=14, fontweight='bold')

# Individual amenities impact
amenity_impact = []
for amenity in amenity_list:
    has = df[df[f'Has_{amenity}'] == 1]['Price_per_SqFt'].mean()
    amenity_impact.append(has)

axes[1].bar(amenity_list, amenity_impact, color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6'])
axes[1].set_xlabel('Amenity', fontsize=12)
axes[1].set_ylabel('Average Price per SqFt (₹)', fontsize=12)
axes[1].set_title('Q19b: Price per SqFt by Specific Amenities', fontsize=14, fontweight='bold')
axes[1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.savefig('Q19_amenities_effect.png', dpi=150)
plt.close()
print("Saved: Q19_amenities_effect.png")

# Q20: Public Transport Accessibility vs Price/Investment
print("\n--- Q20: Public Transport Accessibility vs Price/Investment ---")
transport_price = df.groupby('Public_Transport_Accessibility')['Price_per_SqFt'].agg(['mean', 'median', 'count'])
print("Price per SqFt by Public Transport:")
print(transport_price.sort_values('median', ascending=False))

# Investment potential analysis
df['Investment_Potential'] = df['Price_per_SqFt'].apply(lambda x: 'Low' if x < df['Price_per_SqFt'].quantile(0.33) 
                                                         else ('High' if x > df['Price_per_SqFt'].quantile(0.67) else 'Medium'))

transport_investment = pd.crosstab(df['Public_Transport_Accessibility'], df['Investment_Potential'], normalize='index') * 100
print("\nInvestment Potential by Transport Access:")
print(transport_investment)

fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Price per SqFt by transport
transport_order = ['Low', 'Medium', 'High']
colors = ['#e74c3c', '#f39c12', '#2ecc71']
bars = axes[0].bar(transport_order, 
                   [transport_price.loc[t, 'median'] for t in transport_order],
                   color=colors)
axes[0].set_xlabel('Public Transport Accessibility', fontsize=12)
axes[0].set_ylabel('Median Price per SqFt (₹)', fontsize=12)
axes[0].set_title('Q20a: Price per SqFt by Transport Access', fontsize=14, fontweight='bold')
for bar, t in zip(bars, transport_order):
    axes[0].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5, 
                 f'₹{transport_price.loc[t, "median"]:.2f}', ha='center', fontsize=11)

# Investment potential by transport
transport_investment_ordered = transport_investment.reindex(transport_order)
transport_investment_ordered.plot(kind='bar', ax=axes[1], color=['#e74c3c', '#f39c12', '#2ecc71'])
axes[1].set_xlabel('Public Transport Accessibility', fontsize=12)
axes[1].set_ylabel('Percentage (%)', fontsize=12)
axes[1].set_title('Q20b: Investment Potential by Transport Access', fontsize=14, fontweight='bold')
axes[1].legend(title='Investment Potential')
axes[1].tick_params(axis='x', rotation=0)

plt.tight_layout()
plt.savefig('Q20_transport_investment.png', dpi=150)
plt.close()
print("Saved: Q20_transport_investment.png")

# ============================================
# SUMMARY STATISTICS
# ============================================
print("\n" + "=" * 60)
print("EDA COMPLETE - SUMMARY")
print("=" * 60)

summary = {
    'Total Properties': len(df),
    'Total States': df['State'].nunique(),
    'Total Cities': df['City'].nunique(),
    'Total Localities': df['Locality'].nunique(),
    'Property Types': df['Property_Type'].nunique(),
    'Price Range (Lakhs)': f"₹{df['Price_in_Lakhs'].min():.2f}L - ₹{df['Price_in_Lakhs'].max():.2f}L",
    'Size Range (SqFt)': f"{df['Size_in_SqFt'].min()} - {df['Size_in_SqFt'].max()}",
    'Average Price': f"₹{df['Price_in_Lakhs'].mean():.2f}L",
    'Average Size': f"{df['Size_in_SqFt'].mean():.0f} SqFt"
}

for key, value in summary.items():
    print(f"{key}: {value}")

print("\n" + "=" * 60)
print("ALL VISUALIZATIONS SAVED SUCCESSFULLY!")
print("=" * 60)
print("\nGenerated Charts:")
charts = [
    "Q1_price_distribution.png", "Q2_size_distribution.png", "Q3_pps_by_property_type.png",
    "Q4_size_vs_price.png", "Q5_outliers.png", "Q6_pps_by_state.png", "Q7_price_by_city.png",
    "Q8_age_by_locality.png", "Q9_bhk_by_city.png", "Q10_price_trends.png",
    "Q11_correlation_heatmap.png", "Q12_schools_vs_pps.png", "Q13_hospitals_vs_pps.png",
    "Q14_price_by_furnished.png", "Q15_pps_by_facing.png", "Q16_owner_type.png",
    "Q17_availability.png", "Q18_parking_effect.png", "Q19_amenities_effect.png",
    "Q20_transport_investment.png"
]
for chart in charts:
    print(f"  - {chart}")
