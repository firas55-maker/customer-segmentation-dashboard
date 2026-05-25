"""
╔══════════════════════════════════════════════════════════════╗
║   Customer Intelligence Suite — Interactive Dashboard        ║
║   Firas Khalfaoui & Amani Allagui  |  PFA 2024–2025         ║
╚══════════════════════════════════════════════════════════════╝

Run: streamlit run dashboard.py
"""

import streamlit as st
import base64
import sys, os

# ─── Page Config ─────────────────────────────────────────────
st.set_page_config(
    page_title="Customer Intelligence Suite",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Load images ─────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(__file__))
try:
    from image_data import IMAGES
except ImportError:
    IMAGES = {}

def img_html(idx, caption="", width="100%"):
    if idx not in IMAGES:
        return f"<p style='color:#888'>Image {idx} not found</p>"
    return f"""
    <div style='text-align:center; margin:8px 0;'>
        <img src='data:image/png;base64,{IMAGES[idx]}' 
             style='width:{width}; border-radius:10px; 
                    box-shadow:0 4px 20px rgba(0,0,0,0.4);'/>
        {"<p style='color:#94a3b8; font-size:0.82em; margin-top:6px;'>" + caption + "</p>" if caption else ""}
    </div>"""

def show_img(idx, caption="", width="100%"):
    st.markdown(img_html(idx, caption, width), unsafe_allow_html=True)

# ─── Global CSS ──────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;600&family=Playfair+Display:wght@700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
    background-color: #080c14;
    color: #e2e8f0;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1b2a 0%, #0a1628 60%, #080c14 100%);
    border-right: 1px solid #1e3a5f44;
}
[data-testid="stSidebar"] .stRadio label {
    color: #94a3b8 !important;
    font-size: 0.88em;
    transition: color 0.2s;
}
[data-testid="stSidebar"] .stRadio label:hover {
    color: #38bdf8 !important;
}

/* Main content */
.main .block-container {
    background: #080c14;
    padding-top: 1.5rem;
    padding-bottom: 3rem;
}

/* ── Tab hero banner ── */
.tab-hero {
    background: linear-gradient(135deg, #0d1b2a 0%, #0f2744 50%, #0d1b2a 100%);
    border: 1px solid #1e3a5f;
    border-radius: 14px;
    padding: 28px 36px;
    margin-bottom: 24px;
    position: relative;
    overflow: hidden;
}
.tab-hero::before {
    content: '';
    position: absolute; top: 0; left: 0; right: 0; bottom: 0;
    background: radial-gradient(ellipse at 80% 50%, #1e3a5f22, transparent 70%);
    pointer-events: none;
}
.tab-hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: 2.1em;
    font-weight: 900;
    margin: 0 0 6px 0;
    background: linear-gradient(90deg, #38bdf8, #818cf8);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.tab-hero p {
    color: #94a3b8;
    font-size: 0.95em;
    line-height: 1.6;
    margin: 0;
}

/* ── Section cards ── */
.section-card {
    background: #0d1b2a;
    border: 1px solid #1e3a5f55;
    border-radius: 12px;
    padding: 20px 24px;
    margin-bottom: 20px;
}
.section-title {
    font-size: 1.05em;
    font-weight: 700;
    color: #38bdf8;
    margin: 0 0 12px 0;
    display: flex;
    align-items: center;
    gap: 8px;
    letter-spacing: 0.02em;
    text-transform: uppercase;
    font-size: 0.78em;
}

/* ── Insight boxes ── */
.insight-box {
    background: linear-gradient(135deg, #0f2744, #0d1b2a);
    border-left: 3px solid #38bdf8;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 14px 0;
    font-size: 0.9em;
    line-height: 1.7;
    color: #cbd5e1;
}
.insight-box strong {
    color: #38bdf8;
}

.warning-box {
    background: linear-gradient(135deg, #1c1006, #0d1b2a);
    border-left: 3px solid #f59e0b;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 14px 0;
    font-size: 0.9em;
    line-height: 1.7;
    color: #fcd34d;
}

.success-box {
    background: linear-gradient(135deg, #052e16, #0d1b2a);
    border-left: 3px solid #22c55e;
    border-radius: 0 8px 8px 0;
    padding: 14px 18px;
    margin: 14px 0;
    font-size: 0.9em;
    line-height: 1.7;
    color: #86efac;
}

/* ── KPI metric pills ── */
.kpi-row {
    display: flex;
    gap: 14px;
    flex-wrap: wrap;
    margin: 16px 0;
}
.kpi-pill {
    background: linear-gradient(135deg, #0f2744, #13243d);
    border: 1px solid #1e3a5f;
    border-radius: 10px;
    padding: 14px 20px;
    min-width: 140px;
    flex: 1;
}
.kpi-pill .label {
    font-size: 0.72em;
    color: #64748b;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-weight: 600;
}
.kpi-pill .value {
    font-family: 'JetBrains Mono', monospace;
    font-size: 1.5em;
    font-weight: 600;
    color: #38bdf8;
    margin-top: 4px;
}
.kpi-pill .sub {
    font-size: 0.72em;
    color: #64748b;
    margin-top: 2px;
}

/* ── Cluster profile cards ── */
.cluster-card {
    border-radius: 12px;
    padding: 20px;
    margin-bottom: 16px;
}
.cluster-0 { background: linear-gradient(135deg, #1a0a2e, #0d1b2a); border: 1px solid #7c3aed55; }
.cluster-1 { background: linear-gradient(135deg, #0a2218, #0d1b2a); border: 1px solid #059669 55; }
.cluster-2 { background: linear-gradient(135deg, #1a0a0a, #0d1b2a); border: 1px solid #dc262655; }
.cluster-badge-0 { background: #7c3aed22; color: #a78bfa; border: 1px solid #7c3aed44; }
.cluster-badge-1 { background: #05966922; color: #34d399; border: 1px solid #05966944; }
.cluster-badge-2 { background: #dc262622; color: #f87171; border: 1px solid #dc262644; }
.cluster-badge {
    display: inline-block; border-radius: 20px; padding: 3px 12px;
    font-size: 0.75em; font-weight: 700; letter-spacing: 0.05em;
    text-transform: uppercase; margin-bottom: 10px;
}
.cluster-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.3em;
    font-weight: 700;
    margin: 6px 0;
}
.cluster-rfm {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.8em;
    color: #94a3b8;
    margin: 8px 0;
}
.bullet-list { list-style: none; padding: 0; margin: 10px 0; }
.bullet-list li { padding: 4px 0; font-size: 0.88em; color: #cbd5e1; line-height: 1.5; }
.bullet-list li::before { content: '→ '; color: #38bdf8; font-weight: 700; }

/* ── Table styling ── */
.styled-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.88em;
    margin: 14px 0;
}
.styled-table th {
    background: #0f2744;
    color: #38bdf8;
    padding: 10px 14px;
    text-align: left;
    font-weight: 600;
    border-bottom: 1px solid #1e3a5f;
    text-transform: uppercase;
    font-size: 0.78em;
    letter-spacing: 0.05em;
}
.styled-table td {
    padding: 9px 14px;
    border-bottom: 1px solid #1e3a5f33;
    color: #cbd5e1;
}
.styled-table tr:hover td { background: #0f274422; }

/* Streamlit overrides */
h1, h2, h3, h4 { color: #e2e8f0 !important; }
.stTabs [data-baseweb="tab-list"] { gap: 4px; background: transparent; }
.stTabs [data-baseweb="tab"] {
    background: #0d1b2a;
    border: 1px solid #1e3a5f;
    border-radius: 8px;
    color: #64748b;
    font-size: 0.82em;
    font-weight: 600;
    padding: 8px 16px;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #0f2744, #1e3a5f) !important;
    color: #38bdf8 !important;
    border-color: #38bdf855 !important;
}
hr { border-color: #1e3a5f44 !important; }
</style>
""", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# SIDEBAR
# ══════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding:20px 0 14px;'>
        <div style='font-size:2.4em;'>🛒</div>
        <div style='font-family:"Playfair Display",serif; font-size:1.15em; 
                    font-weight:900; color:#38bdf8; line-height:1.2;'>
            Customer<br>Intelligence Suite
        </div>
        <div style='font-size:0.72em; color:#64748b; margin-top:6px;'>
            Unsupervised Segmentation & LLM Profiling
        </div>
    </div>
    <hr style='border-color:#1e3a5f44; margin:0 0 16px;'/>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='font-size:0.7em; color:#64748b; text-transform:uppercase; 
                letter-spacing:0.1em; font-weight:700; margin-bottom:8px;'>
        Navigation
    </div>
    """, unsafe_allow_html=True)

    tab_labels = [
        "📋 Project Overview",
        "📊 Initial Data Analysis",
        "📈 Univariate Analysis",
        "🔗 Bivariate Analysis",
        "🧹 Data Cleaning",
        "⚙️ Feature Engineering",
        "🔍 Outlier Detection",
        "📐 PCA & Dimensionality",
        "🤖 K-Means Clustering",
        "🧠 LLM Cluster Profiling",
    ]

    selected = st.radio("", tab_labels, label_visibility="collapsed")

    st.markdown("""
    <hr style='border-color:#1e3a5f44; margin:20px 0 14px;'/>
    <div style='font-size:0.72em; color:#475569; line-height:1.6;'>
        <div style='color:#64748b; font-weight:600; margin-bottom:6px;'>PROJECT DETAILS</div>
        <div>👥 Firas Khalfaoui & Amani Allagui</div>
        <div>📅 Academic Year 2024–2025</div>
        <div>🗃️ UCI Online Retail Dataset</div>
        <div>📦 541,909 Transactions · 37 Countries</div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 1 — PROJECT OVERVIEW
# ══════════════════════════════════════════════════════════════
if selected == tab_labels[0]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🛒 Customer Intelligence Suite</h1>
        <p>Unsupervised Segmentation & LLM-Augmented Profiling of E-Commerce Customers<br>
        <em>Final-Year Project (PFA) · 2024–2025</em></p>
    </div>
    """, unsafe_allow_html=True)

    # KPI strip
    st.markdown("""
    <div class='kpi-row'>
        <div class='kpi-pill'>
            <div class='label'>Total Transactions</div>
            <div class='value'>541,909</div>
            <div class='sub'>Raw records</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Countries</div>
            <div class='value'>37</div>
            <div class='sub'>International reach</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Unique Customers</div>
            <div class='value'>4,372</div>
            <div class='sub'>With CustomerID</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Observation Window</div>
            <div class='value'>12 mo</div>
            <div class='sub'>Dec 2010 – Dec 2011</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Clusters Found</div>
            <div class='value'>3</div>
            <div class='sub'>K-Means optimal K</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Variance Retained</div>
            <div class='value'>~80%</div>
            <div class='sub'>Via 6 PCA components</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📌 Project Synopsis</div>
        <p style='font-size:0.9em; color:#cbd5e1; line-height:1.7;'>
        This project applies <strong style='color:#38bdf8;'>unsupervised machine learning</strong> 
        to a real-world UK-based e-commerce dataset to answer a critical business question:
        </p>
        <div class='insight-box'>
        <em>"Who are our customers — really — and how should we engage each group differently?"</em>
        </div>
        <p style='font-size:0.88em; color:#94a3b8; line-height:1.7;'>
        We follow a rigorous pipeline: from raw transaction data to <strong>RFM feature engineering</strong>, 
        <strong>dimensionality reduction via PCA</strong>, <strong>K-Means clustering</strong>, 
        and finally <strong>LLM-powered segment interpretation</strong> using state-of-the-art language models.
        </p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>🗃️ Dataset Overview</div>
        <table class='styled-table'>
        <tr><th>Column</th><th>Description</th></tr>
        <tr><td>InvoiceNo</td><td>Unique invoice; "C" prefix = cancellation</td></tr>
        <tr><td>StockCode</td><td>Product code (5-digit standard)</td></tr>
        <tr><td>Description</td><td>Product name / description</td></tr>
        <tr><td>Quantity</td><td>Units per transaction</td></tr>
        <tr><td>InvoiceDate</td><td>Timestamp of transaction</td></tr>
        <tr><td>UnitPrice</td><td>Price per unit (GBP £)</td></tr>
        <tr><td>CustomerID</td><td>Unique customer identifier</td></tr>
        <tr><td>Country</td><td>Customer residence country</td></tr>
        </table>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>🎯 Project Objectives</div>
        <table class='styled-table'>
        <tr><th>#</th><th>Objective</th></tr>
        <tr><td>1</td><td>Understand revenue dynamics through deep EDA</td></tr>
        <tr><td>2</td><td>Engineer behavioral features (RFM, AOV, Intensity, Stability)</td></tr>
        <tr><td>3</td><td>Detect outliers robustly using Isolation Forest</td></tr>
        <tr><td>4</td><td>Reduce dimensionality with PCA (≥80% variance)</td></tr>
        <tr><td>5</td><td>Segment customers into interpretable clusters via K-Means</td></tr>
        <tr><td>6</td><td>Validate with Silhouette, Calinski-Harabasz, Davies-Bouldin</td></tr>
        <tr><td>7</td><td>Enrich profiles with LLM-generated marketing personas</td></tr>
        </table>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>🛠️ Technology Stack</div>
        <div style='display:flex; flex-wrap:wrap; gap:8px; margin-top:10px;'>
        """ + "".join([
            f"<span style='background:#0f2744; border:1px solid #1e3a5f; border-radius:6px; "
            f"padding:5px 12px; font-size:0.78em; color:#94a3b8; font-family:\"JetBrains Mono\",monospace;'>{t}</span>"
            for t in ["Python", "Pandas", "NumPy", "Scikit-learn", "Plotly", "Seaborn",
                      "KMeans", "PCA", "IsolationForest", "LLMs (OpenRouter)", "Streamlit", "Yellowbrick"]
        ]) + """
        </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>🏆 Pipeline at a Glance</div>
        <table class='styled-table'>
        <tr><th>Stage</th><th>Achievement</th></tr>
        <tr><td>EDA</td><td>Q4 seasonality, mid-week peaks, UK concentration</td></tr>
        <tr><td>Feature Eng.</td><td>12+ behavioral features engineered</td></tr>
        <tr><td>Outlier Det.</td><td>~5% anomalous customers isolated</td></tr>
        <tr><td>PCA</td><td>12 features → 6 PCs, ~80% variance retained</td></tr>
        <tr><td>Clustering</td><td>K=3 validated with 3 quality metrics</td></tr>
        <tr><td>LLM Layer</td><td>3 models: LLaMA, Mixtral, Qwen</td></tr>
        </table>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 2 — INITIAL DATA ANALYSIS
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[1]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>📊 Initial Data Analysis</h1>
        <p>First-pass exploration of the dataset's shape, schema, and statistical profile. 
        Understanding structure before analysis prevents compounding errors downstream.</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class='insight-box'>
    <strong>Purpose:</strong> Perform a first-pass exploration to understand the shape, schema, and 
    statistical profile of the raw dataset. This stage identifies data types, missing values, 
    and provides descriptive statistics that frame all subsequent analytical decisions.
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1, 1])

    with col1:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📋 Dataset Schema</div>
        <table class='styled-table'>
        <tr><th>Column</th><th>Non-Null Count</th><th>Dtype</th></tr>
        <tr><td>InvoiceNo</td><td>541,909</td><td>object</td></tr>
        <tr><td>StockCode</td><td>535,874</td><td>object</td></tr>
        <tr><td>Description</td><td>534,420</td><td>object</td></tr>
        <tr><td>Quantity</td><td>535,874</td><td>int64</td></tr>
        <tr><td>InvoiceDate</td><td>535,874</td><td>datetime64</td></tr>
        <tr><td>UnitPrice</td><td>535,874</td><td>float64</td></tr>
        <tr><td>CustomerID</td><td>406,829</td><td>float64</td></tr>
        <tr><td>Country</td><td>541,909</td><td>object</td></tr>
        </table>
        <div class='insight-box' style='margin-top:12px;'>
        <strong>Key observation:</strong> CustomerID has 135,080 missing values (~25%) — 
        transactions without a customer ID are excluded from customer-level analysis.
        </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📈 Descriptive Statistics</div>
        <table class='styled-table'>
        <tr><th>Stat</th><th>Quantity</th><th>UnitPrice</th></tr>
        <tr><td>count</td><td>541,909</td><td>541,909</td></tr>
        <tr><td>mean</td><td>9.55</td><td>4.61</td></tr>
        <tr><td>std</td><td>218.08</td><td>96.76</td></tr>
        <tr><td>min</td><td>-80,995</td><td>-11,062.06</td></tr>
        <tr><td>25%</td><td>1</td><td>1.25</td></tr>
        <tr><td>50%</td><td>3</td><td>2.08</td></tr>
        <tr><td>75%</td><td>10</td><td>4.13</td></tr>
        <tr><td>max</td><td>80,995</td><td>38,970.00</td></tr>
        </table>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>⚠️ Data Quality Flags</div>
        <div class='warning-box'>
            <strong>Negative Quantities & Prices:</strong> These represent cancelled/returned orders 
            (InvoiceNo starting with "C") — must be handled in cleaning.
        </div>
        <div class='warning-box'>
            <strong>Missing CustomerID:</strong> ~25% of rows have no customer ID — 
            these are excluded from RFM analysis but retained for product analysis.
        </div>
        <div class='warning-box'>
            <strong>Extreme Outliers:</strong> Max quantity = 80,995 and max price = £38,970 
            suggest wholesale/B2B customers that need separate treatment.
        </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>🌍 Geographic Distribution</div>
    <p style='font-size:0.88em; color:#94a3b8;'>
    The dataset spans <strong style='color:#38bdf8;'>37 countries</strong>, with the United Kingdom 
    accounting for ~90% of all transactions. This UK-heavy concentration shapes nearly every 
    downstream analysis and must be accounted for in any geographic comparison.
    </p>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 3 — UNIVARIATE ANALYSIS
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[2]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>📈 Univariate Analysis</h1>
        <p>Analyzing the distribution of individual variables to understand the business rhythm — 
        revenue seasonality, customer activity patterns, basket sizes, and product concentration.</p>
    </div>
    """, unsafe_allow_html=True)

    # Row 1: Monthly Revenue + Active Customers
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>📅 Monthly Revenue Trend</div>", unsafe_allow_html=True)
        show_img(0, "Monthly revenue across the observation window (Dec 2010 – Dec 2011)")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Q4 Seasonality Spike:</strong> Revenue peaks dramatically in November 2011, 
        consistent with Black Friday and Christmas gift purchasing. The Q4 spike is 2–3× the 
        baseline monthly revenue, confirming strong seasonal dependency. Marketing budgets 
        should be weighted heavily toward Q3-end through Q4.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>👥 Active Customers Per Month</div>", unsafe_allow_html=True)
        show_img(1, "Unique customers placing at least one order per month")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Customer Activity Mirrors Revenue:</strong> Active customer count tracks 
        revenue closely, but the Q4 spike in revenue is steeper than the spike in customer count — 
        meaning existing customers spend <em>more</em> during the holiday season, not just more 
        customers shopping. This signals strong <strong>basket value inflation</strong>, not just 
        acquisition.
        </div></div>
        """, unsafe_allow_html=True)

    # Row 2: Basket Size + Transaction Value
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🛒 Basket Size Distribution</div>", unsafe_allow_html=True)
        show_img(2, "Frequency distribution of items per transaction")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Right-Skewed Basket Sizes:</strong> The overwhelming majority of transactions 
        contain small quantities (1–10 items). A long tail of bulk orders exists but is rare. 
        The median basket is 3 items, suggesting a gifting/impulse-purchase driven retail model.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>💰 Transaction Value Distribution</div>", unsafe_allow_html=True)
        show_img(3, "Distribution of total transaction value (Quantity × UnitPrice)")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Power-Law Distribution:</strong> Transaction value is highly right-skewed. 
        Most purchases are of low value (£5–£50), while a small number of transactions 
        contribute disproportionately to total revenue. The top 5% of transactions likely 
        account for 50%+ of total revenue — a classic Pareto pattern.
        </div></div>
        """, unsafe_allow_html=True)

    # Row 3: Top selling + Box plots
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🏆 Top-Selling Products</div>", unsafe_allow_html=True)
        show_img(4, "10 most frequently sold products by transaction count")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 SKU Concentration:</strong> The top 10 products are heavily concentrated 
        in <strong>decorative/seasonal items</strong> (gift bags, candles, ornaments). This retail 
        specialization in home decor/gifting products explains the pronounced Q4 seasonality. 
        High product concentration also means supply chain risk if any top SKU becomes unavailable.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>📦 Quantity & Price Box Plots</div>", unsafe_allow_html=True)
        show_img(5, "Statistical spread of Quantity and UnitPrice — extreme outliers visible")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Extreme Outlier Severity:</strong> Both Quantity and UnitPrice show extreme 
        upper outliers extending far beyond the IQR. For Quantity, values > 1,000 units likely 
        represent wholesale/B2B buyers. For UnitPrice, items > £100 are specialty products. 
        These outliers severely distort any distance-based algorithm if left untreated.
        </div></div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 4 — BIVARIATE ANALYSIS
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[3]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🔗 Bivariate Analysis</h1>
        <p>Investigating relationships between variables to surface pricing dynamics, 
        geographic concentration, temporal patterns, and bulk-buying behavior.</p>
    </div>
    """, unsafe_allow_html=True)

    # Correlation + Country heatmap
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🔗 Correlation Matrix</div>", unsafe_allow_html=True)
        show_img(6, "Linear correlations between Quantity, UnitPrice, and TotalPrice")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Pricing Dynamics:</strong> Near-zero or mildly negative correlation between 
        Quantity and UnitPrice reveals a <strong>bulk purchasing pattern</strong> — higher quantities 
        are associated with lower unit prices, consistent with wholesale/volume discounting behavior. 
        TotalPrice correlates positively with both, confirming it captures overall transaction size.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>🌍 Revenue by Country</div>", unsafe_allow_html=True)
        show_img(7, "Revenue and transaction analysis by top countries")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 UK Dominance & International Opportunity:</strong> The UK overwhelmingly dominates 
        by transaction <em>volume</em> (~90%), but several European countries (Netherlands, EIRE, Germany, 
        France) show higher <strong>average transaction values</strong> — international customers 
        buy less frequently but spend more per order.
        </div></div>
        """, unsafe_allow_html=True)

    # Scatter plots
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>⚡ Quantity vs. Unit Price (Full Range)</div>", unsafe_allow_html=True)
        show_img(8, "Scatter of all transactions — full range including outliers")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Outlier Clusters Visible:</strong> The full-range scatter clearly shows two 
        distinct outlier populations: extremely high-quantity buyers (wholesale/B2B) and 
        extremely high-price items (specialty products). The vast majority of transactions 
        cluster near the origin.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>🔍 Quantity vs. Price (Zoomed View)</div>", unsafe_allow_html=True)
        show_img(9, "Focused scatter — Quantity < 1000 to reveal core customer behavior")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Core Customer Behavior:</strong> Within the normal operating range, a dense 
        cluster of <strong>low-quantity/moderate-price</strong> transactions dominates. A secondary 
        population of medium-quantity/low-price transactions represents regular retail buyers. 
        The inverse relationship between quantity and price is now clearly visible.
        </div></div>
        """, unsafe_allow_html=True)

    # Geographic + Day/Hour
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🗺️ Geographic Revenue Analysis</div>", unsafe_allow_html=True)
        show_img(10, "Average transaction value and transaction volume by country (top 10)")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Dual-Lens Geographic View:</strong> Comparing average transaction value vs. 
        transaction volume by country reveals a clear <strong>volume-value trade-off</strong>: 
        UK leads on volume, but international markets (especially Netherlands, Australia, Japan) 
        punch above their weight on average transaction value — prime targets for focused ad spend.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>📅 Best Day & Best Hour to Sell</div>", unsafe_allow_html=True)
        col_a, col_b = st.columns(2)
        with col_a:
            show_img(11, "Revenue by day of week")
        with col_b:
            show_img(12, "Revenue by hour of day")
        st.markdown("""
        <div class='kpi-row' style='margin-top:10px;'>
            <div class='kpi-pill'>
                <div class='label'>Best Day</div>
                <div class='value' style='font-size:1.1em;'>Thursday</div>
                <div class='sub'>£2,099,373 total sales</div>
            </div>
            <div class='kpi-pill'>
                <div class='label'>Best Hour</div>
                <div class='value' style='font-size:1.1em;'>12:00</div>
                <div class='sub'>£1,353,656 total sales</div>
            </div>
        </div>
        <div class='insight-box' style='margin-top:8px;'>
        <strong>💡 Mid-Week Morning Commerce:</strong> Revenue peaks mid-week (Tue–Thu) and drops 
        sharply on weekends — counter-intuitive for a consumer retailer. This is explained by the 
        significant B2B/wholesale buyer segment that orders during business hours. Flash sales 
        and email campaigns should be timed for <strong>Thursday mornings</strong>.
        </div></div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 5 — DATA CLEANING
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[4]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🧹 Data Cleaning & Quality Assurance</h1>
        <p>Transforming raw transaction data into a reliable, analysis-ready dataset through 
        systematic treatment of missing values, duplicates, cancellations, anomalies, and outliers.</p>
    </div>
    """, unsafe_allow_html=True)

    # Missing values viz
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>❓ Missing Values — Before Cleaning</div>", unsafe_allow_html=True)
        show_img(13, "Missingness map before cleaning")
        st.markdown("""
        <table class='styled-table'>
        <tr><th>Column</th><th>Missing Values</th><th>% Missing</th></tr>
        <tr><td>CustomerID</td><td>135,080</td><td style='color:#f87171;'>24.93%</td></tr>
        <tr><td>Description</td><td>1,454</td><td style='color:#fbbf24;'>0.27%</td></tr>
        <tr><td>Others</td><td>0</td><td style='color:#34d399;'>0.00%</td></tr>
        </table>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>✅ Missing Values — After Cleaning</div>", unsafe_allow_html=True)
        show_img(14, "Missingness map after cleaning — all zeros")
        st.markdown("""
        <div class='success-box'>
        <strong>Zero missing values achieved.</strong> Rows without CustomerID were removed as 
        they cannot be attributed to a specific customer for RFM analysis. Description nulls 
        were cleaned or removed. The cleaned dataset retains full integrity.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    # Cleaning steps
    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>🔧 Cleaning Pipeline — Step by Step</div>
    <table class='styled-table'>
    <tr><th>Step</th><th>Action</th><th>Rationale</th><th>Impact</th></tr>
    <tr>
        <td>5.1</td>
        <td><strong>Missing Values</strong></td>
        <td>Remove rows with null CustomerID; fill/drop null Descriptions</td>
        <td>–135,080 rows (CustomerID-less)</td>
    </tr>
    <tr>
        <td>5.2</td>
        <td><strong>Duplicates</strong></td>
        <td>Identify and remove exact duplicate rows</td>
        <td>Preserves record integrity</td>
    </tr>
    <tr>
        <td>5.3</td>
        <td><strong>Cancellations</strong></td>
        <td>Filter InvoiceNo starting with "C" (2.21% of data)</td>
        <td>Removes ~11,963 cancelled transactions</td>
    </tr>
    <tr>
        <td>5.4</td>
        <td><strong>StockCode Anomalies</strong></td>
        <td>Remove non-product codes: POST, D, C2, M, BANK CHARGES, PADS, DOT, CRUK</td>
        <td>Removes administrative entries</td>
    </tr>
    <tr>
        <td>5.5</td>
        <td><strong>Description Cleaning</strong></td>
        <td>Standardize to uppercase; remove service-related entries (0.02%)</td>
        <td>Text consistency for product analysis</td>
    </tr>
    <tr>
        <td>5.6</td>
        <td><strong>Zero Unit Prices</strong></td>
        <td>Remove transactions with UnitPrice = 0 (samples/giveaways)</td>
        <td>Eliminates non-commercial transactions</td>
    </tr>
    <tr>
        <td>5.7</td>
        <td><strong>Outlier Treatment</strong></td>
        <td>Cap extreme Quantity and UnitPrice values at 99.9th percentile</td>
        <td>Preserves distribution shape while limiting extreme influence</td>
    </tr>
    </table>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🔢 StockCode Anomalies</div>", unsafe_allow_html=True)
        show_img(15, "Distribution of character frequencies in StockCodes")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 5-Character Standard:</strong> Valid product StockCodes follow a 5-character 
        numeric pattern (3,595 unique SKUs). Codes like POST, D, C2, M, BANK CHARGES are 
        administrative placeholders — removing them cleans the product catalog.
        </div>
        """, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📊 Cancellation Strategy</div>
        <div class='kpi-row'>
            <div class='kpi-pill'>
                <div class='label'>Cancellation Rate</div>
                <div class='value'>2.21%</div>
                <div class='sub'>Of all transactions</div>
            </div>
            <div class='kpi-pill'>
                <div class='label'>Strategy</div>
                <div class='value' style='font-size:0.9em;'>Remove</div>
                <div class='sub'>Exclude from analysis</div>
            </div>
        </div>
        <div class='insight-box'>
        <strong>Decision Rationale:</strong> Since the project objective is to cluster customers 
        based on <em>positive purchasing behavior</em>, cancelled transactions are excluded entirely. 
        Including returns would distort Frequency and Monetary features, artificially reducing 
        apparent customer engagement.
        </div>
        </div>
        """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 6 — FEATURE ENGINEERING
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[5]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>⚙️ Feature Engineering</h1>
        <p>Distilling raw transactional records into a rich, customer-level behavioral feature matrix 
        that captures spending patterns, loyalty, timing preferences, and engagement stability.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns([1.2, 1])
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>📊 RFM Feature Distributions</div>", unsafe_allow_html=True)
        show_img(16, "Distributions of Recency, Frequency, and Monetary — pre-scaling")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 RFM Skewness:</strong> Recency is heavily skewed (most customers bought 
        recently). Monetary is extremely skewed (few customers spend a lot). Frequency is 
        right-skewed (most customers buy infrequently). These distributions mandate normalization 
        before any distance-based clustering.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>🧩 Feature Glossary</div>
        <table class='styled-table'>
        <tr><th>Feature</th><th>Definition</th></tr>
        <tr><td><strong>Recency</strong></td><td>Days since last purchase</td></tr>
        <tr><td><strong>Frequency</strong></td><td>Number of distinct invoices</td></tr>
        <tr><td><strong>Monetary</strong></td><td>Total revenue per customer</td></tr>
        <tr><td><strong>AOV</strong></td><td>Average Order Value = Monetary / Frequency</td></tr>
        <tr><td><strong>Total_Quantity</strong></td><td>Sum of all units bought</td></tr>
        <tr><td><strong>Fav. Day</strong></td><td>Most frequent shopping day of week</td></tr>
        <tr><td><strong>Fav. Hour</strong></td><td>Most frequent purchase hour</td></tr>
        <tr><td><strong>Country</strong></td><td>Encoded residence country</td></tr>
        <tr><td><strong>Purchase Intensity</strong></td><td>Frequency / Active days</td></tr>
        <tr><td><strong>Stability Index</strong></td><td>Frequency × (1 / Recency)</td></tr>
        <tr><td><strong>R/F/M Scores</strong></td><td>Quartile-based 1–4 scores</td></tr>
        <tr><td><strong>RFM Score</strong></td><td>Combined R+F+M score (3–12)</td></tr>
        </table>
        </div>
        """, unsafe_allow_html=True)

    # Feature detail cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>💰 AOV — Average Order Value</div>
        <p style='font-size:0.88em; color:#cbd5e1; line-height:1.6;'>
        <code style='background:#0f2744; padding:2px 6px; border-radius:4px; font-family:"JetBrains Mono",monospace;'>
        AOV = Monetary / Frequency</code><br><br>
        Distinguishes <strong>high-spenders per order</strong> from high-frequency/low-value buyers. 
        A customer who buys twice and spends £1,000 has the same Monetary as one who buys 10 times 
        for £100 each — but very different behavior and lifetime value trajectory.
        </p>
        <div class='insight-box'>
        <strong>Business Use:</strong> High-AOV segments respond well to premium product launches 
        and bundling strategies.
        </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>⚡ Purchase Intensity</div>
        <p style='font-size:0.88em; color:#cbd5e1; line-height:1.6;'>
        <code style='background:#0f2744; padding:2px 6px; border-radius:4px; font-family:"JetBrains Mono",monospace;'>
        Intensity = Frequency / Active Days</code><br><br>
        Captures how <strong>concentrated</strong> purchasing behavior is. High intensity = very 
        active in a short time window. Can identify new-but-engaged customers or corporate buyers 
        placing batch orders.
        </p>
        <div class='insight-box'>
        <strong>Example:</strong> Intensity = 17 means this customer made 17 purchases per 
        active day — likely a business account.
        </div>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📏 Stability Index</div>
        <p style='font-size:0.88em; color:#cbd5e1; line-height:1.6;'>
        <code style='background:#0f2744; padding:2px 6px; border-radius:4px; font-family:"JetBrains Mono",monospace;'>
        Stability = Frequency × (1 / Recency)</code><br><br>
        Rewards customers who <strong>buy often AND recently</strong>. A customer with high 
        frequency but very old last purchase gets penalized — correctly identifying at-risk customers 
        who used to be loyal.
        </p>
        <div class='insight-box'>
        <strong>High value:</strong> Buys often & recently (loyal)<br>
        <strong>Low value:</strong> Inactive or unstable engagement
        </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>🏅 RFM Scoring System</div>
    <p style='font-size:0.88em; color:#94a3b8; line-height:1.6; margin-bottom:14px;'>
    Each RFM dimension is scored 1–4 using quartile binning. Recency scoring is <em>inverted</em> 
    (lower recency = more recent = score 4). The combined RFM Score (3–12) provides a single 
    behavioral ranking for each customer.
    </p>
    <div class='kpi-row'>
        <div class='kpi-pill'>
            <div class='label'>Score Range</div>
            <div class='value'>3 – 12</div>
            <div class='sub'>Combined RFM score</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Top Quartile</div>
            <div class='value'>Score 4</div>
            <div class='sub'>Best 25% per dimension</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Recency Note</div>
            <div class='value' style='font-size:0.85em;'>Inverted</div>
            <div class='sub'>Lower days → score 4</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Total Features</div>
            <div class='value'>14</div>
            <div class='sub'>Customer-level features</div>
        </div>
    </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 7 — OUTLIER DETECTION
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[6]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🔍 Outlier Detection & Treatment</h1>
        <p>Identifying and isolating anomalous customer profiles using Isolation Forest — 
        preventing extreme behavioral outliers from distorting cluster centroids and 
        misrepresenting the mainstream customer base.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🌲 Isolation Forest — Outlier Map</div>", unsafe_allow_html=True)
        show_img(17, "Isolation Forest anomaly scores projected onto customer space")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Algorithm Choice:</strong> Isolation Forest was selected over IQR-based methods 
        because it handles <strong>multivariate outliers</strong> in high-dimensional feature spaces. 
        It isolates anomalies by randomly partitioning data — outliers require fewer partitions 
        to isolate (shorter paths = more anomalous). Contamination parameter set to 0.05 
        (~5% of customers flagged).
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>📊 Outlier Profile Comparison</div>", unsafe_allow_html=True)
        show_img(18, "Outlier vs. normal customer profiles across RFM dimensions")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Outlier Characteristics:</strong> Flagged outliers typically represent 
        <strong>extreme high-frequency, high-monetary customers</strong> — likely wholesale buyers 
        or business accounts. Including them in the main clustering would pull cluster centroids 
        toward extreme values, creating misleading "average" customer profiles for the majority.
        </div></div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>⚖️ Treatment Strategy</div>
    <div style='display:grid; grid-template-columns:1fr 1fr; gap:16px; margin-top:12px;'>
        <div>
        <div class='warning-box'>
        <strong>Why not delete outliers entirely?</strong><br>
        Wholesale/B2B customers represent real revenue. Deleting them would be losing 
        legitimate business intelligence. Their behavioral patterns deserve separate analysis, 
        not erasure.
        </div>
        </div>
        <div>
        <div class='success-box'>
        <strong>Solution: Separate & Preserve</strong><br>
        Outliers are <em>flagged and separated</em> into a dedicated dataframe. The main 
        clustering pipeline operates on the cleaned, outlier-free dataset. Outlier profiles 
        are analyzed independently for B2B strategy development.
        </div>
        </div>
    </div>
    <div class='kpi-row' style='margin-top:16px;'>
        <div class='kpi-pill'>
            <div class='label'>Customers Analyzed</div>
            <div class='value'>4,281</div>
            <div class='sub'>After outlier separation</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Outliers Flagged</div>
            <div class='value'>~215</div>
            <div class='sub'>~5% of customer base</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Contamination Param</div>
            <div class='value'>0.05</div>
            <div class='sub'>Isolation Forest setting</div>
        </div>
        <div class='kpi-pill'>
            <div class='label'>Signal Integrity</div>
            <div class='value'>✓ High</div>
            <div class='sub'>Outlier influence removed</div>
        </div>
    </div>
    </div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 8 — PCA & DIMENSIONALITY REDUCTION
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[7]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>📐 Feature Scaling & Dimensionality Reduction (PCA)</h1>
        <p>Normalizing the feature space for distance-based algorithms and reducing 12+ dimensions 
        to 6 principal components while preserving ~80% of total variance.</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>📉 PCA Scree Plot — Explained Variance</div>", unsafe_allow_html=True)
        show_img(19, "Variance explained per principal component (individual + cumulative)")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Information Compression:</strong> PCA compresses a 12+ dimensional customer 
        feature space into 6 principal components capturing ~80% of total variance. This eliminates 
        multicollinearity (which was confirmed between RFM and derived features), reduces 
        computational load, and removes noise dimensions that would confuse K-Means.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='section-card'>
        <div class='section-title'>📊 Explained Variance Per Component</div>
        <table class='styled-table'>
        <tr><th>Component</th><th>Variance Explained</th><th>Cumulative</th></tr>
        <tr><td>PC1</td><td>27.5%</td><td style='color:#38bdf8;'>27.5%</td></tr>
        <tr><td>PC2</td><td>20.7%</td><td style='color:#38bdf8;'>48.2%</td></tr>
        <tr><td>PC3</td><td>11.7%</td><td style='color:#38bdf8;'>59.9%</td></tr>
        <tr><td>PC4</td><td>9.3%</td><td style='color:#38bdf8;'>69.2%</td></tr>
        <tr><td>PC5</td><td>6.3%</td><td style='color:#38bdf8;'>75.5%</td></tr>
        <tr><td>PC6</td><td>~4.5%</td><td style='color:#22c55e; font-weight:700;'>~80.0%</td></tr>
        </table>
        <div class='success-box' style='margin-top:10px;'>
        <strong>80% threshold achieved with 6 components</strong> — 
        optimal compression retaining analytical signal.
        </div>
        </div>
        """, unsafe_allow_html=True)

    # Correlation circle + PCA space
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>⭕ Correlation Circle (Variable Map)</div>", unsafe_allow_html=True)
        show_img(20, "Variables projected onto PC1–PC2 plane — direction = correlation, length = contribution")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Variable Relationships:</strong> The correlation circle reveals how features 
        project onto the first two PCs. Variables pointing in the same direction are positively 
        correlated. Variables near the circle edge contribute strongly to the PC. 
        Frequency, Monetary, and Total_Quantity cluster together — confirming their 
        intercorrelation and justifying dimensionality reduction.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>🌐 Customers in PCA Space</div>", unsafe_allow_html=True)
        show_img(21, "Customer scatter in PC1–PC2 space — pre-clustering structure visible")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Pre-Clustering Structure:</strong> Even before applying K-Means, the PCA 
        projection reveals visible groupings and density variations in customer space. This 
        validates that meaningful structure exists in the data — a prerequisite for clustering 
        to produce interpretable, non-arbitrary segments.
        </div></div>
        """, unsafe_allow_html=True)

    # PCA loadings heatmap
    st.markdown("<div class='section-card'><div class='section-title'>🗺️ PCA Loadings Heatmap</div>", unsafe_allow_html=True)
    show_img(22, "Heatmap of feature contributions (loadings) to each principal component")
    st.markdown("""
    <div class='insight-box'>
    <strong>💡 Component Interpretation:</strong> The heatmap reveals which original features 
    drive each PC. <strong>PC1</strong> is dominated by Frequency, Total_Quantity, and Monetary 
    — representing overall purchase volume. <strong>PC2</strong> captures timing/recency signals. 
    This interpretability allows us to attach meaning to the cluster positions in PCA space, 
    bridging statistical output with business narrative.
    </div></div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 9 — K-MEANS CLUSTERING
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[8]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🤖 K-Means Customer Clustering</h1>
        <p>Applying K-Means clustering in PCA space to partition the customer base into 
        homogeneous, actionable segments — validated with three complementary quality metrics.</p>
    </div>
    """, unsafe_allow_html=True)

    # Elbow + Silhouette
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>📐 Elbow Method — Optimal K Selection</div>", unsafe_allow_html=True)
        show_img(23, "Within-cluster sum of squares vs. number of clusters")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 K=3 Selected:</strong> The elbow plot shows a clear inflection point at K=3 — 
        beyond this, adding clusters yields diminishing returns in inertia reduction. K=3 also 
        aligns with the intuitive business segmentation: Champions, Loyalists, At-Risk.
        </div>
        <div class='kpi-row'>
            <div class='kpi-pill'>
                <div class='label'>Optimal K</div>
                <div class='value'>3</div>
                <div class='sub'>Elbow method result</div>
            </div>
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>🔷 Silhouette Analysis</div>", unsafe_allow_html=True)
        show_img(24, "Silhouette coefficients per sample — per cluster visualization")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Cluster Cohesion:</strong> The silhouette plot confirms K=3 produces the 
        most consistent within-cluster cohesion. Each cluster shows a relatively uniform 
        silhouette coefficient without the "thin sliver" patterns that indicate poor separation. 
        The global silhouette score of <strong>0.281</strong> is acceptable for real-world 
        multi-dimensional customer data.
        </div></div>
        """, unsafe_allow_html=True)

    # Cluster visualizations
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("<div class='section-card'><div class='section-title'>🌐 Cluster Visualization in PCA Space</div>", unsafe_allow_html=True)
        show_img(25, "K-Means cluster assignments projected onto PC1–PC2")
        st.markdown("""
        <div class='insight-box'>
        <strong>💡 Cluster Geometry:</strong> The 3 clusters show reasonable separation in 
        PCA space. Cluster 0 (Champions) occupies the high-volume region. Cluster 1 (Loyalists) 
        forms a mid-range group. Cluster 2 (At-Risk/Dormant) clusters in the low-engagement 
        corner. Some overlap is expected — real customer behavior is continuous, not discrete.
        </div></div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("<div class='section-card'><div class='section-title'>📊 Clustering Quality Metrics</div>", unsafe_allow_html=True)
        show_img(26, "Radar/bar chart of clustering validation metrics")
        st.markdown("""
        <table class='styled-table'>
        <tr><th>Metric</th><th>Value</th><th>Interpretation</th></tr>
        <tr><td>Observations</td><td>4,281</td><td>Customers analyzed</td></tr>
        <tr><td>Silhouette Score</td><td style='color:#38bdf8;'>0.2809</td><td>Higher is better (0–1)</td></tr>
        <tr><td>Calinski-Harabasz</td><td style='color:#38bdf8;'>1,351.30</td><td>Higher is better</td></tr>
        <tr><td>Davies-Bouldin</td><td style='color:#38bdf8;'>1.2250</td><td>Lower is better</td></tr>
        </table>
        <div class='insight-box' style='margin-top:10px;'>
        <strong>All three metrics agree: K=3 is valid.</strong> The Calinski-Harabasz score 
        of 1,351 is strong, indicating well-separated dense clusters. DB score of 1.22 
        is acceptable for overlapping real-world behavioral data.
        </div></div>
        """, unsafe_allow_html=True)

    # Additional cluster viz
    st.markdown("<div class='section-card'><div class='section-title'>🗺️ 3D Cluster Space</div>", unsafe_allow_html=True)
    show_img(27, "Customers plotted in 3D PCA space (PC1, PC2, PC3) with cluster coloring")
    st.markdown("""
    <div class='insight-box'>
    <strong>💡 Three-Dimensional Separation:</strong> Adding the third principal component 
    reveals additional separation that is not visible in 2D projections. The 3D view confirms 
    that the 3-cluster solution achieves genuine volumetric separation in the compressed 
    feature space — not just a 2D artifact.
    </div></div>
    """, unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════
# TAB 10 — LLM CLUSTER PROFILING
# ══════════════════════════════════════════════════════════════
elif selected == tab_labels[9]:
    st.markdown("""
    <div class='tab-hero'>
        <h1>🧠 LLM-Augmented Cluster Profiling</h1>
        <p>Leveraging state-of-the-art Large Language Models (LLaMA, Mixtral, Qwen) to synthesize 
        quantitative cluster statistics into actionable marketing personas and business strategies.</p>
    </div>
    """, unsafe_allow_html=True)

    # Paradigm shift table
    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>🔄 Paradigm Shift — Traditional vs. LLM-Augmented</div>
    <table class='styled-table'>
    <tr><th>Traditional Approach</th><th>LLM-Augmented Approach</th></tr>
    <tr><td>Centroid statistics table</td><td>Rich narrative persona description</td></tr>
    <tr><td>Generic "Cluster 0/1/2" labels</td><td>Memorable, meaningful segment names</td></tr>
    <tr><td>Analyst interprets and writes strategies manually</td><td>LLM generates strategies in seconds</td></tr>
    <tr><td>Single interpretation</td><td>Multi-model triangulation (3 LLMs)</td></tr>
    </table>
    <div class='insight-box' style='margin-top:12px;'>
    <strong>Models Used:</strong> meta-llama/llama-3-8b-instruct · Mixtral 8x7B · Qwen2.5 7B Instruct — 
    accessed via OpenRouter API. Each model was prompted with the cluster's mean RFM statistics 
    and asked to produce a persona name, behavioral description, and actionable marketing strategies.
    </div>
    </div>
    """, unsafe_allow_html=True)

    # RFM Stats
    st.markdown("""
    <div class='kpi-row'>
        <div class='kpi-pill' style='min-width:200px;'>
            <div class='label'>Cluster 0 — Champions</div>
            <div class='value' style='font-size:0.9em; color:#a78bfa;'>R: 92 · F: 4.0 · M: £1,121</div>
            <div class='sub'>High frequency, high spend, recent</div>
        </div>
        <div class='kpi-pill' style='min-width:200px;'>
            <div class='label'>Cluster 1 — Loyalists</div>
            <div class='value' style='font-size:0.9em; color:#34d399;'>R: mid · F: mid · M: mid</div>
            <div class='sub'>Consistent, engaged, growing</div>
        </div>
        <div class='kpi-pill' style='min-width:200px;'>
            <div class='label'>Cluster 2 — At-Risk</div>
            <div class='value' style='font-size:0.9em; color:#f87171;'>R: high · F: low · M: low</div>
            <div class='sub'>Lapsed, dormant, need reactivation</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Cluster cards
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='cluster-card cluster-0'>
            <span class='cluster-badge cluster-badge-0'>Cluster 0</span>
            <div class='cluster-name' style='color:#a78bfa;'>💎 Champion Customers</div>
            <div class='cluster-rfm'>R: 91.52 · F: 3.997 · M: £1,120.84</div>
            <p style='font-size:0.85em; color:#c4b5fd; line-height:1.6; margin:10px 0;'>
            Active, frequent, high-spending customers who have interacted with the brand in 
            the last few months. They appear loyal and valuable — a "Premium, Loyal, Regular Purchaser" 
            per Qwen's analysis. LLaMA named them <em>"Diamondbacks"</em> for their loyalty and value.
            </p>
            <ul class='bullet-list'>
                <li>Launch exclusive loyalty tier with early access to new collections</li>
                <li>Deploy referral program with 10–15% commission on referred orders</li>
                <li>Personalized offers and priority customer service</li>
                <li>Assign dedicated account manager for top-10% by monetary value</li>
                <li>Product recommendations based on purchase history</li>
                <li>Re-engagement campaigns via personalized email & social ads</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='cluster-card cluster-1'>
            <span class='cluster-badge cluster-badge-1'>Cluster 1</span>
            <div class='cluster-name' style='color:#34d399;'>🟢 Engaged Loyalists</div>
            <div class='cluster-rfm'>R: moderate · F: moderate · M: moderate</div>
            <p style='font-size:0.85em; color:#86efac; line-height:1.6; margin:10px 0;'>
            Consistent and valuable shoppers with steady purchasing patterns. High monetary 
            value with frequent purchases — Mixtral describes them as making "frequent purchases 
            at high monetary value." They have strong retention potential if properly nurtured.
            </p>
            <ul class='bullet-list'>
                <li>Implement "streak" email rewarding consecutive-month purchases</li>
                <li>Cross-sell adjacent product categories based on history</li>
                <li>A/B test free shipping thresholds to nudge AOV upward</li>
                <li>Highlight new/relevant products via targeted campaigns</li>
                <li>Offer loyalty rewards to increase purchase frequency</li>
                <li>Monitor feedback and respond promptly to any concerns</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='cluster-card cluster-2'>
            <span class='cluster-badge cluster-badge-2'>Cluster 2</span>
            <div class='cluster-name' style='color:#f87171;'>🔴 Dormant / At-Risk</div>
            <div class='cluster-rfm'>R: high (old) · F: low · M: low</div>
            <p style='font-size:0.85em; color:#fca5a5; line-height:1.6; margin:10px 0;'>
            Customers who haven't purchased recently and show low engagement signals. 
            Their Stability Index is low — they either churned or are on the verge of it. 
            Win-back campaigns are the primary intervention tool for this segment.
            </p>
            <ul class='bullet-list'>
                <li>Trigger 3-email win-back sequence at 60, 90, 120 days of inactivity</li>
                <li>Offer time-limited reactivation discount (15–20%)</li>
                <li>Survey non-responders to understand churn reasons</li>
                <li>Retargeting ads on social media to re-engage interest</li>
                <li>Preference surveys — their feedback is a product roadmap input</li>
                <li>Sunset truly unresponsive customers to reduce list cost</li>
            </ul>
        </div>
        """, unsafe_allow_html=True)

    # Models comparison
    st.markdown("""
    <div class='section-card' style='margin-top:16px;'>
    <div class='section-title'>🤖 Multi-Model LLM Results — Cluster 0 Comparison</div>
    <table class='styled-table'>
    <tr><th>Model</th><th>Segment Name Given</th><th>Key Behavioral Insight</th><th>Primary Strategy</th></tr>
    <tr>
        <td><strong>LLaMA 3 8B</strong></td>
        <td><em style='color:#a78bfa;'>"Diamondbacks"</em></td>
        <td>Loyal, financially valuable, high recency & frequency scores</td>
        <td>Personalized offers + exclusive loyalty tier + priority service</td>
    </tr>
    <tr>
        <td><strong>Mixtral 8x7B</strong></td>
        <td><em style='color:#a78bfa;'>"Consistent & Valuable Shoppers"</em></td>
        <td>£1,120/year average spend, ~4 purchases/year, recently active</td>
        <td>Personalized outreach + loyalty rewards + exceptional service</td>
    </tr>
    <tr>
        <td><strong>Qwen2.5 7B</strong></td>
        <td><em style='color:#a78bfa;'>"Premium, Loyal, Regular Purchaser"</em></td>
        <td>Active high-spender, still engaged, needs re-engagement nudge</td>
        <td>Re-engagement campaigns + loyalty bonuses + product bundles</td>
    </tr>
    </table>
    <div class='insight-box' style='margin-top:12px;'>
    <strong>Consensus:</strong> All three models independently converge on the same core interpretation — 
    Cluster 0 represents high-value loyal customers worth protecting and rewarding. This multi-model 
    triangulation <strong>validates the qualitative interpretation</strong> of quantitative centroids.
    </div>
    </div>
    """, unsafe_allow_html=True)

    # Conclusion
    st.markdown("""
    <div class='section-card'>
    <div class='section-title'>🏁 Strategic Recommendations Summary</div>
    <div style='display:grid; grid-template-columns:1fr 1fr 1fr; gap:14px; margin-top:12px;'>
        <div style='background:#1a0a2e; border:1px solid #7c3aed44; border-radius:10px; padding:16px;'>
            <div style='color:#a78bfa; font-weight:700; font-size:0.85em; margin-bottom:8px;'>💎 CHAMPIONS</div>
            <div style='font-size:0.82em; color:#c4b5fd; line-height:1.6;'>
            Protect, reward, and leverage as brand advocates. Exclusive loyalty tier, 
            referral programs, dedicated account management.
            </div>
        </div>
        <div style='background:#0a2218; border:1px solid #05966944; border-radius:10px; padding:16px;'>
            <div style='color:#34d399; font-weight:700; font-size:0.85em; margin-bottom:8px;'>🟢 LOYALISTS</div>
            <div style='font-size:0.82em; color:#86efac; line-height:1.6;'>
            Deepen relationship and increase purchase frequency. Streak programs, 
            cross-sell campaigns, AOV-lifting shipping thresholds.
            </div>
        </div>
        <div style='background:#1a0a0a; border:1px solid #dc262644; border-radius:10px; padding:16px;'>
            <div style='color:#f87171; font-weight:700; font-size:0.85em; margin-bottom:8px;'>🔴 AT-RISK</div>
            <div style='font-size:0.82em; color:#fca5a5; line-height:1.6;'>
            Reactivate with targeted win-back campaigns. 3-email sequence, 
            time-limited discounts, churn reason surveys.
            </div>
        </div>
    </div>
    <div class='insight-box' style='margin-top:16px;'>
    <strong>Project Impact:</strong> This notebook demonstrates that <em>unsupervised machine learning, 
    thoughtfully applied and LLM-augmented</em>, can convert transactional noise into strategic clarity. 
    The methodology is generalizable to any e-commerce dataset and the framework is production-deployable.
    <br><br>
    <em style='color:#64748b;'>"The goal of data science is not a model — it is a decision made better."</em>
    </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style='text-align:center; padding:20px; color:#475569; font-size:0.78em; margin-top:20px;'>
        © 2025 — Firas Khalfaoui & Amani Allagui — Final Year Project (PFA) · 2024–2025
    </div>
    """, unsafe_allow_html=True)
    