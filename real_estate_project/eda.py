# ============================================
# eda.py
# CLI script for generating visualizations
# ============================================
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def run_eda():
    # Setup
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "data", "cleaned_data.csv")
    save_dir = os.path.join(base_dir, "eda_visuals")
    os.makedirs(save_dir, exist_ok=True)

    print(f"Loading data from {data_path}...")
    df = pd.read_csv(data_path)

    sns.set_theme(style="whitegrid")
    plt.rcParams["figure.figsize"] = (12, 7)

    # 1. Price Distribution
    plt.figure()
    sns.histplot(df["Price_in_Lakhs"], bins=30, kde=True, color="blue")
    plt.title("Property Price Distribution")
    plt.savefig(os.path.join(save_dir, "01_price_distribution.png"))
    plt.close()

    # 2. Avg Price by City
    plt.figure()
    df.groupby("City")["Price_in_Lakhs"].mean().sort_values(ascending=False).head(10).plot(kind="bar", color="teal")
    plt.title("Top 10 Cities by Avg Price")
    plt.savefig(os.path.join(save_dir, "02_avg_price_city.png"))
    plt.close()

    # 3. BHK Distribution
    plt.figure()
    df["BHK"].value_counts().plot(kind="pie", autopct="%1.1f%%")
    plt.title("BHK Distribution")
    plt.savefig(os.path.join(save_dir, "03_bhk_distribution.png"))
    plt.close()

    # 4. Amenities vs Price
    plt.figure()
    sns.boxplot(x="Amenities_Level", y="Price_in_Lakhs", data=df, order=["Low", "Medium", "High"])
    plt.title("Impact of Amenities on Price")
    plt.savefig(os.path.join(save_dir, "04_amenities_vs_price.png"))
    plt.close()

    # 5. Correlation Heatmap
    plt.figure(figsize=(10, 8))
    num_df = df.select_dtypes(include=[np.number])
    sns.heatmap(num_df.corr(), annot=True, fmt=".2f", cmap="coolwarm")
    plt.title("Feature Correlation Heatmap")
    plt.savefig(os.path.join(save_dir, "05_correlation_heatmap.png"))
    plt.close()

    print(f"All visuals saved to {save_dir}")

if __name__ == "__main__":
    run_eda()
