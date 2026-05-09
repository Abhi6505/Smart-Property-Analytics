# ============================================
# app.py - Real Estate Investment Advisor
# Premium Dark-Theme Dashboard (NO ML)
# ============================================
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="PropVision AI", page_icon="🏙️", layout="wide")

# ══════════════════════════════════════════════
# PREMIUM CSS
# ══════════════════════════════════════════════
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&display=swap');

/* ── Global ── */
*, html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif !important;
}
.main { 
    background-color: #05070a;
    background-image: radial-gradient(circle at 50% 0%, #1e1b4b 0%, #05070a 70%);
}
.block-container { padding-top: 2rem; }

/* ── Hide default header/footer ── */
header[data-testid="stHeader"] { background: transparent; }
footer { display: none; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: #0a0e1a !important;
    border-right: 1px solid rgba(99,102,241,0.2);
}
section[data-testid="stSidebar"] .stMarkdown * { color: #c7d2fe !important; }
section[data-testid="stSidebar"] label { color: #818cf8 !important; font-weight: 600; }

/* Fix broken icon text */
.material-icons, [class^="st-"] {
    font-family: 'Material Icons' !important;
}
button[title="Collapse sidebar"] { color: #818cf8 !important; }

/* ── Premium Hero Banner ── */
.hero-banner {
    background: linear-gradient(135deg, #4338ca 0%, #6366f1 100%);
    border-radius: 24px;
    padding: 40px;
    margin-bottom: 30px;
    position: relative;
    overflow: hidden;
    box-shadow: 0 20px 50px rgba(99,102,241,0.3);
}
.hero-banner::after {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: url('https://www.transparenttextures.com/patterns/cubes.png');
    opacity: 0.1;
}
.hero-title { font-size: 2.8rem; font-weight: 800; color: #fff; margin: 0; }
.hero-sub { font-size: 1.1rem; color: #e0e7ff; margin-top: 8px; opacity: 0.9; }

/* ── Glass Metric Cards ── */
.metric-row { display: flex; gap: 20px; margin-bottom: 30px; }
.metric-card {
    flex: 1;
    background: rgba(30,27,75,0.4);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(99,102,241,0.2);
    border-radius: 20px;
    padding: 25px;
    text-align: center;
    transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
}
.metric-card:hover {
    transform: translateY(-8px);
    border-color: rgba(99,102,241,0.6);
    box-shadow: 0 15px 40px rgba(99,102,241,0.2);
}
.metric-icon { font-size: 2rem; margin-bottom: 8px; }
.metric-value { font-size: 2rem; font-weight: 700; color: #fff; }
.metric-label { font-size: 0.75rem; color: #818cf8; text-transform: uppercase; letter-spacing: 2px; margin-top: 6px; }

/* ── Rule Items ── */
.rule-item {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 18px 24px;
    margin: 12px 0;
    border-radius: 16px;
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.05);
    transition: all 0.3s ease;
}
.rule-pass { border-left: 5px solid #10b981; background: rgba(16,185,129,0.05); }
.rule-fail { border-left: 5px solid #ef4444; background: rgba(239,68,68,0.05); }
.rule-item:hover { background: rgba(255,255,255,0.07); transform: scale(1.02); }

/* ── Verdicts ── */
.verdict-good {
    background: linear-gradient(135deg, #065f46 0%, #10b981 100%);
    border-radius: 24px;
    padding: 40px;
    text-align: center;
    color: white;
    box-shadow: 0 15px 45px rgba(16,185,129,0.3);
}
.verdict-bad {
    background: linear-gradient(135deg, #991b1b 0%, #ef4444 100%);
    border-radius: 24px;
    padding: 40px;
    text-align: center;
    color: white;
    box-shadow: 0 15px 45px rgba(239,68,68,0.3);
}

/* ── Section Header ── */
.section-hdr {
    font-size: 1.5rem;
    font-weight: 700;
    color: #fff;
    margin: 30px 0 20px 0;
    display: flex;
    align-items: center;
    gap: 12px;
}
.section-hdr::after {
    content: '';
    flex: 1;
    height: 1px;
    background: linear-gradient(90deg, rgba(99,102,241,0.3), transparent);
}

/* ── Tabs ── */
.stTabs [data-baseweb="tab-list"] { gap: 12px; }
.stTabs [data-baseweb="tab"] {
    background: rgba(30,27,75,0.3);
    border-radius: 12px;
    padding: 12px 30px;
    color: #a5b4fc;
    border: 1px solid rgba(99,102,241,0.1);
}
.stTabs [aria-selected="true"] {
    background: #6366f1 !important;
    color: #fff !important;
    box-shadow: 0 10px 25px rgba(99,102,241,0.4);
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #4338ca, #6366f1) !important;
    color: white !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 12px 30px !important;
    font-weight: 600 !important;
    font-size: 1rem !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(99,102,241,0.3) !important;
}
.stButton > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 8px 30px rgba(99,102,241,0.5) !important;
}

/* ── Input fields ── */
.stNumberInput input, .stTextInput input {
    background: rgba(30,27,75,0.6) !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
    color: #e0e7ff !important;
    border-radius: 10px !important;
}
.stSelectbox > div > div {
    background: rgba(30,27,75,0.6) !important;
    border: 1px solid rgba(99,102,241,0.3) !important;
    color: #e0e7ff !important;
    border-radius: 10px !important;
}

/* ── Divider ── */
hr { border-color: rgba(99,102,241,0.15) !important; }

/* ── Dataframe ── */
.stDataFrame { border-radius: 16px; overflow: hidden; }

/* ── Footer ── */
.app-footer {
    text-align: center;
    color: #4b5563;
    padding: 20px;
    font-size: 0.85rem;
    border-top: 1px solid rgba(99,102,241,0.1);
    margin-top: 30px;
}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# LOAD DATA
# ══════════════════════════════════════════════
import os

@st.cache_data
def load_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    data_path = os.path.join(base_dir, "data", "cleaned_data.csv")
    return pd.read_csv(data_path)

df = load_data()
MEDIAN_PPSF = df["Price_per_SqFt"].median()
MEDIAN_SCHOOLS = df["Nearby_Schools"].median()

# ══════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 🏙️ PropVision")
    st.markdown("---")
    selected_city = st.selectbox("🏢 City", sorted(df["City"].unique()))
    selected_types = st.multiselect("🏠 Property Type", sorted(df["Property_Type"].unique()),
                                    default=sorted(df["Property_Type"].unique()))
    budget = st.slider("💰 Budget (Lakhs)",
                       float(df["Price_in_Lakhs"].min()),
                       float(df["Price_in_Lakhs"].max()),
                       (float(df["Price_in_Lakhs"].min()), float(df["Price_in_Lakhs"].max())),
                       step=5.0)
    st.markdown("---")
    st.markdown("**Investment Logic:**")
    st.markdown("✅ Price is below city average")
    st.markdown("✅ Good facilities (Medium/High)")
    st.markdown("✅ Good transport (Medium/High)")
    st.markdown("✅ Good school network nearby")
    st.markdown("✅ Semi or Fully Furnished")

filtered = df[
    (df["City"] == selected_city) &
    (df["Property_Type"].isin(selected_types)) &
    (df["Price_in_Lakhs"].between(budget[0], budget[1]))
]

# ══════════════════════════════════════════════
# HERO BANNER
# ══════════════════════════════════════════════
st.markdown("""
<div class="hero-banner">
    <div class="hero-title">🏙️ PropVision &mdash; Real Estate Investment Advisor</div>
    <div class="hero-sub">Identify smart investments & understand price factors using data-driven analysis</div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# METRIC CARDS
# ══════════════════════════════════════════════
avg_price = filtered["Price_in_Lakhs"].mean() if len(filtered) > 0 else 0
avg_ppsf = filtered["Price_per_SqFt"].mean() if len(filtered) > 0 else 0
good_count = int(filtered["Good_Investment"].sum()) if len(filtered) > 0 else 0

st.markdown(f"""
<div class="metric-row">
    <div class="metric-card">
        <div class="metric-icon">📊</div>
        <div class="metric-value">{len(filtered):,}</div>
        <div class="metric-label">Properties Found</div>
    </div>
    <div class="metric-card">
        <div class="metric-icon">💰</div>
        <div class="metric-value">Rs {avg_price:,.1f}L</div>
        <div class="metric-label">Avg Price</div>
    </div>
    <div class="metric-card">
        <div class="metric-icon">📐</div>
        <div class="metric-value">Rs {avg_ppsf:,.0f}</div>
        <div class="metric-label">Avg Price / SqFt</div>
    </div>
    <div class="metric-card">
        <div class="metric-icon">🏆</div>
        <div class="metric-value">{good_count:,}</div>
        <div class="metric-label">Good Investments</div>
    </div>
</div>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
# PLOTLY THEME
# ══════════════════════════════════════════════
PLOT_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="Space Grotesk", color="#c7d2fe"),
    title_font=dict(size=16, color="#e0e7ff"),
    margin=dict(l=40, r=20, t=50, b=40),
)

# ══════════════════════════════════════════════
# TABS
# ══════════════════════════════════════════════
tab1, tab2, tab3 = st.tabs(["💡 Investment Checker", "📊 Market Insights", "📋 Data Explorer"])

# ─── TAB 1: INVESTMENT CHECKER ───
with tab1:
    st.markdown('<div class="section-hdr">Property Investment Checker</div>', unsafe_allow_html=True)
    st.markdown('<p style="color:#94a3b8; margin-bottom:18px;">Enter property details below to check if it qualifies as a good investment.</p>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        in_price = st.number_input("💰 Price (Lakhs)", value=75.0, step=1.0, min_value=1.0)
        in_size = st.number_input("📐 Size (SqFt)", value=1200, step=50, min_value=100)
        in_amenities = st.selectbox("🏊 Amenities Level", ["Low", "Medium", "High"], index=2)
    with col2:
        in_transport = st.selectbox("🚌 Transport Access", ["Low", "Medium", "High"], index=2)
        in_schools = st.number_input("🏫 Nearby Schools", value=5, step=1, min_value=0)
        in_furnished = st.selectbox("🛋️ Furnishing", ["Unfurnished", "Semi-furnished", "Furnished"], index=1)
        in_bhk = st.slider("🛏️ BHK", 1, 10, 2)

    if st.button("🔍  Analyze Investment", use_container_width=True):
        ppsf = (in_price * 100000) / in_size
        r1 = ppsf < MEDIAN_PPSF
        r2 = in_amenities in ["Medium", "High"]
        r3 = in_transport in ["Medium", "High"]
        r4 = in_schools >= MEDIAN_SCHOOLS
        r5 = in_furnished != "Unfurnished"
        is_good = r1 and r2 and r3 and r4 and r5

        st.markdown("---")
        c_left, c_right = st.columns([1, 1])

        with c_left:
            st.markdown('<div class="glass-card">', unsafe_allow_html=True)
            st.markdown('<div class="section-hdr">Rules Evaluation</div>', unsafe_allow_html=True)

            def rule_html(passed, label, status_passed, status_failed):
                cls = "rule-pass" if passed else "rule-fail"
                icon = "✅" if passed else "❌"
                status = status_passed if passed else status_failed
                return f"""
                <div class="rule-item {cls}">
                    <div style="font-weight:700; flex:1;">{label}</div>
                    <div style="font-size:0.85rem; opacity:0.9;">{icon} {status}</div>
                </div>
                """

            st.markdown(rule_html(r1, "💰 Price Value", "Good Value (Cheaper)", "Expensive (Above Average)"), unsafe_allow_html=True)
            st.markdown(rule_html(r2, "🏊 Facilities", "Good (Med/High)", "Poor (Low)"), unsafe_allow_html=True)
            st.markdown(rule_html(r3, "🚌 Connectivity", "Good (Med/High)", "Poor (Low)"), unsafe_allow_html=True)
            st.markdown(rule_html(r4, "🏫 Education", "Great School Access", "Fewer Schools Nearby"), unsafe_allow_html=True)
            st.markdown(rule_html(r5, "🛋️ Furnishing", "Semi/Fully Furnished", "Unfurnished"), unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)

        with c_right:
            if is_good:
                st.markdown("""
                <div class="verdict-good">
                    <div style="font-size:3rem; margin-bottom:10px;">✅</div>
                    <h2 style="margin:0; font-size:1.6rem;">GOOD INVESTMENT</h2>
                    <p style="margin-top:12px; opacity:0.9;">Low cost + Great facilities = High demand</p>
                    <p style="opacity:0.8; font-size:0.9rem;">All 5 investment criteria are satisfied!</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                fails = 5 - sum([r1, r2, r3, r4, r5])
                st.markdown(f"""
                <div class="verdict-bad">
                    <div style="font-size:3rem; margin-bottom:10px;">⚠️</div>
                    <h2 style="margin:0; font-size:1.6rem;">NOT RECOMMENDED</h2>
                    <p style="margin-top:12px; opacity:0.9;">{fails} of 5 criteria failed</p>
                    <p style="opacity:0.8; font-size:0.9rem;">Review the failed rules on the left to understand why.</p>
                </div>
                """, unsafe_allow_html=True)

# ─── TAB 2: MARKET INSIGHTS ───
with tab2:
    st.markdown(f'<div class="section-hdr">Market Insights &mdash; {selected_city}</div>', unsafe_allow_html=True)

    if len(filtered) == 0:
        st.warning("No properties match current filters. Adjust the sidebar.")
    else:
        c1, c2 = st.columns(2)
        with c1:
            fig = px.histogram(filtered, x="Price_in_Lakhs", nbins=30,
                               title="Price Distribution",
                               color_discrete_sequence=["#818cf8"])
            fig.update_layout(**PLOT_LAYOUT, bargap=0.08)
            st.plotly_chart(fig, use_container_width=True)

        with c2:
            type_data = filtered.groupby("Property_Type")["Price_per_SqFt"].mean().reset_index()
            fig = px.bar(type_data, x="Property_Type", y="Price_per_SqFt",
                         title="Avg Price/SqFt by Type",
                         color="Property_Type",
                         color_discrete_sequence=["#6366f1","#a78bfa","#c4b5fd"])
            fig.update_layout(**PLOT_LAYOUT, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        c3, c4 = st.columns(2)
        with c3:
            sample = filtered.sample(min(2000, len(filtered)), random_state=42)
            fig = px.scatter(sample, x="Size_in_SqFt", y="Price_in_Lakhs",
                             color="Good_Investment", title="Size vs Price",
                             color_discrete_map={0: "#ef4444", 1: "#10b981"},
                             opacity=0.5)
            fig.update_layout(**PLOT_LAYOUT)
            st.plotly_chart(fig, use_container_width=True)

        with c4:
            fig = px.pie(filtered, names="BHK", title="BHK Distribution", hole=0.45,
                         color_discrete_sequence=px.colors.sequential.Plasma_r)
            fig.update_layout(**PLOT_LAYOUT)
            st.plotly_chart(fig, use_container_width=True)

        c5, c6 = st.columns(2)
        with c5:
            fig = px.box(filtered, x="Amenities_Level", y="Price_in_Lakhs",
                         title="Amenities vs Price",
                         category_orders={"Amenities_Level": ["Low","Medium","High"]},
                         color="Amenities_Level",
                         color_discrete_sequence=["#ef4444","#f59e0b","#10b981"])
            fig.update_layout(**PLOT_LAYOUT, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        with c6:
            fig = px.box(filtered, x="Public_Transport_Accessibility", y="Price_in_Lakhs",
                         title="Transport vs Price",
                         category_orders={"Public_Transport_Accessibility": ["Low","Medium","High"]},
                         color="Public_Transport_Accessibility",
                         color_discrete_sequence=["#64748b","#60a5fa","#818cf8"])
            fig.update_layout(**PLOT_LAYOUT, showlegend=False)
            st.plotly_chart(fig, use_container_width=True)

        # Correlation
        st.markdown('<div class="section-hdr">Correlation Heatmap</div>', unsafe_allow_html=True)
        corr_cols = ["Price_in_Lakhs","Size_in_SqFt","Price_per_SqFt","BHK",
                     "Age_of_Property","Nearby_Schools","Nearby_Hospitals",
                     "Amenities_Count","Good_Investment"]
        corr_cols = [c for c in corr_cols if c in filtered.columns]
        corr = filtered[corr_cols].corr()
        fig = px.imshow(corr, text_auto=".2f", color_continuous_scale="RdBu_r",
                        title="Feature Correlations")
        fig.update_layout(**PLOT_LAYOUT, height=520)
        st.plotly_chart(fig, use_container_width=True)

# ─── TAB 3: DATA EXPLORER ───
with tab3:
    st.markdown('<div class="section-hdr">Explore Properties</div>', unsafe_allow_html=True)
    show_good = st.checkbox("Show only Good Investments", value=False)
    display = filtered[filtered["Good_Investment"] == 1] if show_good else filtered
    cols = ["City","Locality","Property_Type","BHK","Size_in_SqFt",
            "Price_in_Lakhs","Price_per_SqFt","Furnished_Status",
            "Amenities_Level","Public_Transport_Accessibility",
            "Nearby_Schools","Age_of_Property","Good_Investment"]
    cols = [c for c in cols if c in display.columns]
    st.dataframe(display[cols].head(500), use_container_width=True, height=450)
    st.caption(f"Showing {min(500, len(display))} of {len(display)} properties")

# ── Footer ──
st.markdown("""
<div class="app-footer">
    PropVision &bull; Real Estate Investment Advisor &bull; Data-Driven Decisions
</div>
""", unsafe_allow_html=True)
