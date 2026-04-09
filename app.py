import streamlit as st

st.set_page_config(
    page_title="DataLens AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for premium look
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=Inter:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0a0a0f;
}

/* Hide default streamlit elements */
#MainMenu, footer, header {visibility: hidden;}
.block-container { padding-top: 2rem; padding-bottom: 2rem; }

/* Hero header */
.hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 3.2rem;
    font-weight: 800;
    color: #f0f0f0;
    letter-spacing: -1px;
    line-height: 1.1;
}
.hero-accent {
    background: linear-gradient(90deg, #7c3aed, #06b6d4);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
.hero-sub {
    color: #6b7280;
    font-size: 1.05rem;
    font-weight: 300;
    margin-top: 0.5rem;
}

/* Upload zone */
.upload-zone {
    border: 2px dashed #2d2d3a;
    border-radius: 16px;
    padding: 2.5rem;
    text-align: center;
    background: #12121a;
    transition: border-color 0.3s;
}
.upload-zone:hover { border-color: #7c3aed; }

/* Stat cards */
.stat-card {
    background: #12121a;
    border: 1px solid #1e1e2e;
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    margin-bottom: 0.8rem;
}
.stat-label {
    color: #6b7280;
    font-size: 0.75rem;
    text-transform: uppercase;
    letter-spacing: 1px;
    font-weight: 500;
}
.stat-value {
    color: #f0f0f0;
    font-family: 'Syne', sans-serif;
    font-size: 1.6rem;
    font-weight: 700;
}

/* Section headers */
.section-header {
    font-family: 'Syne', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    color: #f0f0f0;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid #1e1e2e;
}

/* Insight box */
.insight-box {
    background: linear-gradient(135deg, #12121a, #1a1a2e);
    border: 1px solid #7c3aed40;
    border-left: 3px solid #7c3aed;
    border-radius: 12px;
    padding: 1.5rem;
    color: #d1d5db;
    line-height: 1.7;
    font-size: 0.95rem;
}

/* Chart type pills */
.chart-pill {
    display: inline-block;
    background: #1e1e2e;
    border: 1px solid #2d2d3a;
    color: #a78bfa;
    padding: 0.3rem 0.8rem;
    border-radius: 20px;
    font-size: 0.8rem;
    font-weight: 500;
    margin: 0.2rem;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0d0d14 !important;
    border-right: 1px solid #1e1e2e;
}
section[data-testid="stSidebar"] * { color: #d1d5db !important; }

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #7c3aed, #06b6d4);
    color: white;
    border: none;
    border-radius: 8px;
    font-family: 'Syne', sans-serif;
    font-weight: 600;
    padding: 0.6rem 1.5rem;
    letter-spacing: 0.5px;
    transition: opacity 0.2s;
}
.stButton > button:hover { opacity: 0.85; color: white; border: none; }

/* Selectbox, multiselect */
.stSelectbox > div > div, .stMultiSelect > div > div {
    background: #12121a !important;
    border-color: #2d2d3a !important;
    color: #f0f0f0 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    background: #12121a;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #6b7280;
    border-radius: 8px;
    font-family: 'Syne', sans-serif;
    font-weight: 600;
}
.stTabs [aria-selected="true"] {
    background: #1e1e2e !important;
    color: #a78bfa !important;
}

/* DataFrame */
.stDataFrame { border-radius: 10px; overflow: hidden; }

/* Spinner */
.stSpinner > div { border-top-color: #7c3aed !important; }

/* Success/warning/error */
.stSuccess { background: #052e16 !important; border-color: #16a34a !important; }
.stWarning { background: #1c1917 !important; border-color: #d97706 !important; }
</style>
""", unsafe_allow_html=True)

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚙️ Settings")
    st.markdown("---")

    anthropic_key = st.text_input(
        "Anthropic API Key",
        type="password",
        placeholder="sk-ant-...",
        help="Required for AI-generated insights"
    )
    if anthropic_key:
        st.session_state["anthropic_key"] = anthropic_key
        st.success("API key saved ✓")

    st.markdown("---")
    st.markdown("### Chart Style")
    chart_theme = st.selectbox("Theme", ["Dark", "Light", "Minimal"], index=0)
    st.session_state["chart_theme"] = chart_theme

    st.markdown("---")
    st.markdown("### About")
    st.markdown("""
    <div style='color:#6b7280;font-size:0.82rem;line-height:1.6'>
    <b style='color:#a78bfa'>DataLens AI</b> automatically detects your data types,
    generates smart visualizations, and uses Claude AI to summarize key insights.<br><br>
    Built for the Co-operative University of Kenya — BSc Data Science Project.<br><br>
    <i>Supports CSV & Excel files.</i>
    </div>
    """, unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class='hero-title'>
    DataLens <span class='hero-accent'>AI</span>
</div>
<div class='hero-sub'>
    Upload a dataset → auto-detect types → generate charts → get AI-powered insights
</div>
<br>
""", unsafe_allow_html=True)

# ── File Upload ───────────────────────────────────────────────────────────────
uploaded_file = st.file_uploader(
    "Drop your CSV or Excel file here",
    type=["csv", "xlsx", "xls"],
    help="Structured tabular data only. Max ~50MB recommended.",
    label_visibility="collapsed"
)

if uploaded_file is None:
    st.markdown("""
    <div class='upload-zone'>
        <div style='font-size:2.5rem'>📂</div>
        <div style='color:#a78bfa;font-family:Syne,sans-serif;font-size:1.1rem;font-weight:700;margin:0.5rem 0'>
            Drag & drop your dataset
        </div>
        <div style='color:#6b7280;font-size:0.85rem'>
            CSV or Excel (.xlsx / .xls) · Structured tabular data
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div class='stat-card'>
            <div style='font-size:1.8rem'>🔍</div>
            <div class='stat-label' style='margin-top:0.5rem'>Auto Detection</div>
            <div style='color:#d1d5db;font-size:0.85rem;margin-top:0.3rem'>
                Automatically classifies numerical, categorical & temporal columns
            </div>
        </div>""", unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='stat-card'>
            <div style='font-size:1.8rem'>📊</div>
            <div class='stat-label' style='margin-top:0.5rem'>Smart Charts</div>
            <div style='color:#d1d5db;font-size:0.85rem;margin-top:0.3rem'>
                Bar, line, scatter, histogram, box, pie — chosen intelligently per column
            </div>
        </div>""", unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='stat-card'>
            <div style='font-size:1.8rem'>🤖</div>
            <div class='stat-label' style='margin-top:0.5rem'>Claude Insights</div>
            <div style='color:#d1d5db;font-size:0.85rem;margin-top:0.3rem'>
                Claude AI reads your charts and writes plain-English summaries
            </div>
        </div>""", unsafe_allow_html=True)

else:
    # Load data
    from utils.data_loader import load_dataset
    from utils.data_analyzer import analyze_dataset
    from utils.visualizer import generate_visualizations
    from utils.ai_insights import get_ai_insights

    with st.spinner("Loading dataset…"):
        df, load_error = load_dataset(uploaded_file)

    if load_error:
        st.error(f"❌ {load_error}")
        st.stop()

    analysis = analyze_dataset(df)

    # ── Dataset Overview ──────────────────────────────────────────────────────
    st.markdown("<div class='section-header'>📋 Dataset Overview</div>", unsafe_allow_html=True)

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Rows", f"{df.shape[0]:,}")
    m2.metric("Columns", df.shape[1])
    m3.metric("Missing Values", f"{analysis['missing_total']:,}")
    m4.metric("Duplicate Rows", f"{analysis['duplicates']:,}")

    # Column type breakdown
    col_l, col_r = st.columns([1, 1])
    with col_l:
        st.markdown("<div class='section-header'>🧬 Column Types</div>", unsafe_allow_html=True)
        type_df = analysis["column_types_df"]
        st.dataframe(type_df, use_container_width=True, hide_index=True)

    with col_r:
        st.markdown("<div class='section-header'>👁️ Data Preview</div>", unsafe_allow_html=True)
        st.dataframe(df.head(8), use_container_width=True)

    st.markdown("---")

    # ── Visualization Tab ─────────────────────────────────────────────────────
    tab1, tab2, tab3 = st.tabs(["📊  Visualizations", "🤖  AI Insights", "📥  Export"])

    with tab1:
        st.markdown("<br>", unsafe_allow_html=True)

        # Column selector
        cols_to_viz = st.multiselect(
            "Select columns to visualize (leave empty for auto-all)",
            options=df.columns.tolist(),
            default=[],
            placeholder="Auto-select all columns…"
        )

        theme = st.session_state.get("chart_theme", "Dark")
        target_cols = cols_to_viz if cols_to_viz else df.columns.tolist()

        with st.spinner("Generating visualizations…"):
            figs = generate_visualizations(df, analysis, target_cols, theme)

        if not figs:
            st.warning("No suitable columns found for visualization.")
        else:
            # Display charts in 2-column grid
            pairs = list(figs.items())
            for i in range(0, len(pairs), 2):
                c1, c2 = st.columns(2)
                with c1:
                    col_name, fig = pairs[i]
                    ctype = analysis["column_type_map"].get(col_name, "")
                    st.markdown(f"<span class='chart-pill'>{ctype}</span> **{col_name}**", unsafe_allow_html=True)
                    st.pyplot(fig, use_container_width=True)
                if i + 1 < len(pairs):
                    with c2:
                        col_name, fig = pairs[i + 1]
                        ctype = analysis["column_type_map"].get(col_name, "")
                        st.markdown(f"<span class='chart-pill'>{ctype}</span> **{col_name}**", unsafe_allow_html=True)
                        st.pyplot(fig, use_container_width=True)

    with tab2:
        st.markdown("<br>", unsafe_allow_html=True)

        api_key = st.session_state.get("anthropic_key", "")
        if not api_key:
            st.warning("⚠️ Please enter your Anthropic API key in the sidebar to enable AI insights.")
        else:
            if st.button("✨ Generate AI Insights", use_container_width=True):
                with st.spinner("Claude is analysing your data…"):
                    insight = get_ai_insights(df, analysis, api_key)

                st.markdown("<div class='section-header'>🤖 Claude's Analysis</div>", unsafe_allow_html=True)
                st.markdown(f"<div class='insight-box'>{insight}</div>", unsafe_allow_html=True)

    with tab3:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='section-header'>📥 Export Options</div>", unsafe_allow_html=True)

        # Export cleaned CSV
        import io
        csv_buffer = io.StringIO()
        df.to_csv(csv_buffer, index=False)
        st.download_button(
            "⬇️ Download Cleaned CSV",
            data=csv_buffer.getvalue(),
            file_name="cleaned_data.csv",
            mime="text/csv",
            use_container_width=True
        )

        # Export charts as zip
        import zipfile, io as bio
        figs_for_export = generate_visualizations(df, analysis, df.columns.tolist(), theme)
        if figs_for_export:
            zip_buf = bio.BytesIO()
            with zipfile.ZipFile(zip_buf, "w") as zf:
                for col_name, fig in figs_for_export.items():
                    img_buf = bio.BytesIO()
                    fig.savefig(img_buf, format="png", dpi=150, bbox_inches="tight",
                                facecolor=fig.get_facecolor())
                    img_buf.seek(0)
                    zf.writestr(f"{col_name}.png", img_buf.read())
            zip_buf.seek(0)
            st.download_button(
                "⬇️ Download All Charts (ZIP)",
                data=zip_buf,
                file_name="charts.zip",
                mime="application/zip",
                use_container_width=True
            )

        # Summary stats
        st.markdown("<br>**Summary Statistics**", unsafe_allow_html=True)
        st.dataframe(df.describe(include="all").T, use_container_width=True)
