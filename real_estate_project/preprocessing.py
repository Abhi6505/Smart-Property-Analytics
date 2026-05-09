# ============================================
# preprocessing.py
# Purpose: Data Cleaning + Feature Engineering
#          + Good Investment Label (Rule-Based)
# ============================================

import pandas as pd
import numpy as np
import os

# ---------- FILE PATHS ----------
BASE_DIR   = os.path.dirname(os.path.abspath(__file__))
RAW_FILE   = os.path.join(BASE_DIR, "data", "india_housing_prices.csv")
CLEAN_FILE = os.path.join(BASE_DIR, "data", "cleaned_data.csv")

# =============================================
# STEP 1 : Load raw data
# =============================================
print("STEP 1 â†’ Loading raw data ...")
df = pd.read_csv(RAW_FILE)
print(f"   Rows : {len(df)},  Columns : {len(df.columns)}")

# =============================================
# STEP 2 : Remove duplicate rows
# =============================================
print("\nSTEP 2 â†’ Removing duplicates ...")
before = len(df)
df.drop_duplicates(inplace=True)
print(f"   Removed : {before - len(df)} duplicates")

# =============================================
# STEP 3 : Handle missing values
# =============================================
print("\nSTEP 3 â†’ Handling missing values ...")

# Parking_Space â†’ fill with 0  (No parking)
df["Parking_Space"] = df["Parking_Space"].fillna("No")

# Nearby_Schools / Nearby_Hospitals â†’ fill with median
df["Nearby_Schools"]   = df["Nearby_Schools"].fillna(df["Nearby_Schools"].median())
df["Nearby_Hospitals"]  = df["Nearby_Hospitals"].fillna(df["Nearby_Hospitals"].median())

# Furnished_Status â†’ fill with "Unfurnished"
df["Furnished_Status"] = df["Furnished_Status"].fillna("Unfurnished")

# Security â†’ fill with "No"
df["Security"] = df["Security"].fillna("No")

# Amenities â†’ fill with empty string
df["Amenities"] = df["Amenities"].fillna("")

print(f"   Missing values left : {df.isnull().sum().sum()}")

# =============================================
# STEP 4 : Fix data types
# =============================================
print("\nSTEP 4 â†’ Fixing data types ...")
df["Nearby_Schools"]  = df["Nearby_Schools"].astype(int)
df["Nearby_Hospitals"] = df["Nearby_Hospitals"].astype(int)

# =============================================
# STEP 5 : Feature Engineering
# =============================================
print("\nSTEP 5 â†’ Feature Engineering ...")

# Price_per_SqFt = (Price_in_Lakhs * 1,00,000) / Size_in_SqFt
df["Price_per_SqFt"] = round((df["Price_in_Lakhs"] * 100000) / df["Size_in_SqFt"], 2)
print("   Created : Price_per_SqFt = Price / Size")

# Age_of_Property = Current year â€“ Year_Built
CURRENT_YEAR = 2025
df["Age_of_Property"] = CURRENT_YEAR - df["Year_Built"]
print(f"   Created : Age_of_Property = {CURRENT_YEAR} â€“ Year_Built")

# Amenities count (how many amenities in the comma-separated list)
df["Amenities_Count"] = df["Amenities"].apply(
    lambda x: len([a.strip() for a in str(x).split(",") if a.strip()]) if pd.notna(x) and str(x).strip() != "" else 0
)

# Amenities level: Low / Medium / High
def amenities_level(count):
    if count >= 4:
        return "High"
    elif count >= 2:
        return "Medium"
    else:
        return "Low"

df["Amenities_Level"] = df["Amenities_Count"].apply(amenities_level)
print("   Created : Amenities_Level (Low / Medium / High)")

# =============================================
# STEP 6 : Good Investment label (RULE-BASED)
# =============================================
print("\nSTEP 6 â†’ Creating Good_Investment label ...")

# Rules from project flow:
#   âœ” Price_per_SqFt is low   (< median)
#   âœ” Amenities are High
#   âœ” Public Transport is High
#   âœ” Schools nearby           (above median)

median_ppsf    = df["Price_per_SqFt"].median()
median_schools = df["Nearby_Schools"].median()

print(f"   Median Price_per_SqFt : â‚¹{median_ppsf:,.0f}")
print(f"   Median Nearby_Schools : {median_schools}")

def is_good_investment(row):
    cheap      = row["Price_per_SqFt"] < median_ppsf
    amenities  = row["Amenities_Level"] in ["Medium", "High"]
    transport  = row["Public_Transport_Accessibility"] in ["Medium", "High"]
    schools    = row["Nearby_Schools"] >= median_schools
    furnished  = row["Furnished_Status"] != "Unfurnished"
    
    if cheap and amenities and transport and schools and furnished:
        return 1
    else:
        return 0

df["Good_Investment"] = df.apply(is_good_investment, axis=1)

good = df["Good_Investment"].sum()
print(f"   Good Investments : {good} / {len(df)}  ({good/len(df)*100:.1f}%)")

# =============================================
# STEP 7 : Save cleaned data
# =============================================
print("\nSTEP 7 â†’ Saving cleaned data ...")
df.to_csv(CLEAN_FILE, index=False)
print(f"   Saved to : {CLEAN_FILE}")
print(f"   Final shape : {df.shape[0]} rows Ã— {df.shape[1]} columns")
print("\nâœ… PREPROCESSING DONE!")

