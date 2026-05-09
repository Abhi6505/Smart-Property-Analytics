# Real Estate Investment Analysis Report

## 1. Executive Summary
The objective of this project is to assist investors in identifying high-value real estate opportunities using data-driven insights. By analyzing 250,000 property records across India, we established a rule-based logic to categorize "Good Investments" based on affordability and infrastructure quality.

## 2. Business Problem
Investors often make decisions based on intuition rather than data, leading to suboptimal returns. Common challenges include:
- Difficulty in identifying undervalued areas.
- Lack of clarity on how infrastructure (schools, transport) impacts price.
- No objective way to compare properties across different cities.

## 3. Data Cleaning & Preprocessing
The raw dataset was processed to ensure high data quality:
- **Missing Values**: 
  - Parking Space: Filled with "No".
  - Schools/Hospitals: Filled with the median value.
  - Furnished Status: Filled with "Unfurnished".
- **Duplicates**: Removed to prevent bias.
- **Feature Engineering**:
  - `Price_per_SqFt`: Calculated as (Price in Lakhs * 100,000) / Size.
  - `Age_of_Property`: Calculated based on the current year (2025).
  - `Amenities_Level`: Categorized as Low, Medium, or High based on the count of facilities.

## 4. Investment Logic
A property is classified as a **Good Investment (1)** if it satisfies ALL the following criteria:
1. **Affordability**: Price per SqFt is below the market median.
2. **Connectivity**: Public Transport Accessibility is "High".
3. **Facilities**: Amenities Level is "High".
4. **Education**: Number of nearby schools is at or above the median.

This logic ensures that "Good Investments" are properties that are relatively cheap but provide premium infrastructure, leading to high future demand.

## 5. Key Exploratory Data Analysis (EDA) Insights
- **Price Distribution**: Most properties are clustered in the 50L - 1.5Cr range.
- **Correlation**: A strong positive correlation exists between property size and price, while a negative correlation exists between age and price.
- **Location**: Cities like Mumbai and Bangalore show the highest Price per SqFt, while tier-2 cities offer better "Value Buy" ratios.
- **Infrastructure**: Properties with High transport accessibility command a 15-20% premium over those with Low accessibility.

## 6. Project Deliverables
- **`preprocessing.py`**: Automated script for data cleaning and labeling.
- **`eda.ipynb`**: Comprehensive Jupyter Notebook with 20 analytical visualizations.
- **`app.py`**: Premium dark-themed Streamlit dashboard for real-time property evaluation.
- **`cleaned_data.csv`**: The processed dataset used for all analyses.

## 7. Conclusion
Using data analysis, we can move beyond guesswork in real estate. The provided toolkit allows users to instantly evaluate properties and understand the underlying market factors affecting prices.
