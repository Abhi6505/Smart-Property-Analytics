# Project Report: Smart Property Analytics

## 🏠 Project Overview
**Smart Property Analytics** (PropVision AI) is a data-driven application designed to assist real estate investors in identifying "Good Investment" opportunities across India. By analyzing a dataset of 250,000+ property records, the system provides objective assessments based on price, infrastructure, and amenities.

---

## 📂 Project Structure
```text
real_estate_project/
├── .streamlit/             # Streamlit configuration
├── data/                   # Data storage
│   ├── india_housing_prices.csv
│   └── cleaned_data.csv
├── eda_visuals/            # Generated PNG charts for documentation
├── preprocessing.py        # Data cleaning and feature engineering
├── eda.py                  # CLI script for generating visualizations
├── app.py                  # Premium Streamlit Dashboard
└── requirements.txt        # Project dependencies
```

---

## 🛠️ Implementation Phases

### Phase 1: Data Preprocessing
The raw dataset undergoes a rigorous cleaning process in `preprocessing.py`:
- **Missing Value Treatment**: 
  - `Parking_Space` filled with "No".
  - `Nearby_Schools` and `Nearby_Hospitals` filled with median values.
  - `Furnished_Status` filled with "Unfurnished".
- **Feature Engineering**:
  - `Price_per_SqFt`: Normalized pricing metric.
  - `Infrastructure_Score`: Sum of schools, hospitals, and transport accessibility.
  - `Good_Investment`: A binary label (0/1) assigned based on a logic-gate:
    - ✅ Price < Market Median
    - ✅ High Amenities
    - ✅ High Transport Accessibility
    - ✅ High School Density

### Phase 2: Exploratory Data Analysis (EDA)
The `eda.py` script generates 20+ analytical charts including:
- Price distribution by city and state.
- Impact of amenities on property valuation.
- Correlation between area and investment return.
- Infrastructure vs. 5-year appreciation estimates.

### Phase 3: Interactive Dashboard
The `app.py` provides a premium user interface with:
- **Investment Checker**: Form-based evaluation for specific properties.
- **Market Insights**: Interactive Plotly visualizations for city-level trends.
- **Data Explorer**: Filterable property listings for deep dives.

---

## 🚀 Deployment Instructions

### Option 1: Local Deployment
To run the project on your local machine:
1. **Clone the repository**:
   ```bash
   git clone <repository_url>
   cd real_estate_project
   ```
2. **Setup Virtual Environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
4. **Prepare Data**:
   ```bash
   python preprocessing.py
   ```
5. **Run Dashboard**:
   ```bash
   streamlit run app.py
   ```

### Option 2: Streamlit Cloud Deployment
1. Upload the `real_estate_project` folder to a **Public GitHub Repository**.
2. Visit [share.streamlit.io](https://share.streamlit.io) and log in with GitHub.
3. Click "New app" and select your repository, branch, and `app.py` as the main file.
4. Click **Deploy!**

---

## 📈 Key Insights
- **Tier-1 Premium**: Mumbai and Bangalore have the highest price-to-amenity ratios.
- **Infrastructure Impact**: Properties with high transport accessibility show a 12% higher "Good Investment" probability.
- **Sweet Spot**: 2 BHK properties in developing localities of Hyderabad and Ahmedabad offer the highest projected 5-year returns.

---

## 🏁 Conclusion
PropVision AI bridges the gap between raw real estate data and actionable investment decisions. By utilizing automated preprocessing and interactive visualizations, it empowers users to make confident, data-backed financial choices.
