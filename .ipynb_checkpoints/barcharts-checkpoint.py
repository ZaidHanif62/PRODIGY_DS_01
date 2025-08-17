import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# 🎨 Custom Page Config
st.set_page_config(page_title="🌍 Population & Demographics Dashboard", layout="wide")

# 🎨 Custom CSS Styling
st.markdown("""
    <style>
        body {
            background-color: #f4f6f8;
        }
        .main {
            background-color: #ffffff;
            padding: 20px;
            border-radius: 10px;
        }
        h1, h2, h3 {
            font-family: 'Segoe UI', sans-serif;
        }
    </style>
""", unsafe_allow_html=True)

st.title("🌍 Population & Demographics Dashboard")
st.markdown("Explore population trends, income groups, and sample age group distributions using interactive visualizations.")

# 📂 Sidebar controls
st.sidebar.header("⚙️ Settings")
latest_year = st.sidebar.selectbox("Select Year", [str(y) for y in range(1960, 2024 + 1)], index=64)
top_n = st.sidebar.slider("Top N Countries", min_value=5, max_value=30, value=20)
st.sidebar.markdown("---")

# --- First Chart: Top N Countries by Population ---
df_pop = pd.read_csv('API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv', skiprows=4)
df_clean_pop = df_pop.dropna(subset=[latest_year])
top_countries = df_clean_pop.sort_values(latest_year, ascending=False).head(top_n)

fig1, axes = plt.subplots(1, 2, figsize=(18, 7))
plt.style.use("seaborn-v0_8-darkgrid")

# Bar chart
bars = axes[0].bar(top_countries['Country Name'], top_countries[latest_year] / 1e6, color="cornflowerblue")
axes[0].set_title(f"Top {top_n} Countries by Population in {latest_year}", fontsize=16, fontweight="bold")
axes[0].set_xlabel('Country', fontsize=14)
axes[0].set_ylabel('Population (Millions)', fontsize=14)
axes[0].tick_params(axis='x', rotation=45)

for bar in bars:
    height = bar.get_height()
    axes[0].text(bar.get_x() + bar.get_width() / 2., height, f'{height:.1f}', ha='center', va='bottom')

# Histogram
axes[1].hist(df_clean_pop[latest_year] / 1e6, bins=30, edgecolor='white', color="salmon")
axes[1].set_title(f"Population Distribution in {latest_year}", fontsize=16, fontweight="bold")
axes[1].set_xlabel('Population (Millions)', fontsize=14)
axes[1].set_ylabel('Number of Countries', fontsize=14)

st.subheader("1️⃣ Global Population Overview")
st.pyplot(fig1)

# --- Second Chart: Distribution by Income Group ---
df_income = pd.read_csv('Metadata_Country_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv')
df_income = df_income[df_income['IncomeGroup'].notna()]
income_distribution = df_income['IncomeGroup'].value_counts()

fig2, ax2 = plt.subplots(figsize=(10, 6))
bars = ax2.bar(income_distribution.index, income_distribution.values, color='mediumseagreen')
ax2.set_title('Distribution of Countries by Income Group', fontsize=16, fontweight="bold")
ax2.set_xlabel('Income Group', fontsize=12)
ax2.set_ylabel('Number of Countries', fontsize=12)
ax2.tick_params(axis='x', rotation=45)

for bar in bars:
    ax2.text(bar.get_x() + bar.get_width() / 2,
             bar.get_height() + 1,
             int(bar.get_height()),
             ha='center',
             va='bottom')

st.subheader("2️⃣ Countries by Income Group")
st.pyplot(fig2)

# --- Third Chart: Sample Population by Age Group ---
df_indicator = pd.read_csv('Metadata_Indicator_API_SP.POP.TOTL_DS2_en_csv_v2_38144.csv')  # Loaded for completeness
age_groups = ['0-9', '10-19', '20-29', '30-39', '40-49', '50-59', '60-69', '70+']
population = np.random.randint(5000000, 15000000, size=len(age_groups))

fig3, ax3 = plt.subplots(figsize=(8, 5))
bars = ax3.bar(age_groups, population, color='darkorange')
ax3.set_title('Sample Population Distribution by Age Group', fontsize=16, fontweight="bold")
ax3.set_xlabel('Age Group')
ax3.set_ylabel('Population Count')
ax3.tick_params(axis='x', rotation=45)

for bar in bars:
    height = bar.get_height()
    ax3.text(bar.get_x() + bar.get_width() / 2, height, f'{height:,}', ha='center', va='bottom')

st.subheader("3️⃣ Age Group Population Distribution (Sample Data)")
st.pyplot(fig3)

st.success("✅ All charts loaded successfully! Adjust filters in the sidebar to explore data.")
