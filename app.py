import streamlit as st
import pandas as pd
from agent import run_ev_literature_agent

# Page setup
st.set_page_config(
    page_title="EV Literature Agent",
    page_icon="ev_icon.svg",
    layout="wide"
)

# Custom CSS for nicer styling
st.markdown("""
<style>
/* Text input label */
[data-testid="stWidgetLabel"] {
    font-size: 28px !important;
    font-weight: 600 !important;
}

/* Text typed by the user */
input {
    font-size: 28px !important;
}

/* Placeholder text */
input::placeholder {
    font-size: 20px !important;
}
            
/* Main title */
.main-title {
    font-size: 56px;
    font-weight: 800;
    color: #0ea5e9;
    margin-bottom: 8px;
}

/* Subtitle */
.subtitle {
    font-size: 24px;
    line-height: 1.6;
    font-weight: 500;
    color: inherit;
    margin-bottom: 35px;
}

/* Info cards */
.info-card {
    background-color: rgba(128,128,128,0.08);
    padding: 28px;
    border-radius: 18px;
    border: 1px solid rgba(128,128,128,0.25);
    margin-bottom: 20px;
}

/* Card titles */
.info-card h3 {
    font-size: 28px;
    margin-bottom: 10px;
}

/* Section headers */
.section-title {
    font-size: 34px;
    font-weight: 800;
    color: #0ea5e9;
    margin-top: 35px;
    margin-bottom: 15px;
}

/* Card text */
.small-text {
    font-size: 20px;
    line-height: 1.7;
    color: inherit;
}

/* Tabs */
button[data-baseweb="tab"] {
    font-size: 20px !important;
    font-weight: 600 !important;
}

/* Metrics */
[data-testid="stMetricValue"] {
    font-size: 42px !important;
}

[data-testid="stMetricLabel"] {
    font-size: 18px !important;
}

/* General text */
p, li {
    font-size: 20px !important;
    line-height: 1.8 !important;
}

</style>
""", unsafe_allow_html=True)

# Header
col1, col2 = st.columns([0.5, 8])

with col1:
    st.image("ev_icon.svg", width=80)

with col2:
    st.markdown(
        '<div class="main-title">EV Research Intelligence Agent</div>',
        unsafe_allow_html=True
    )
    st.markdown(
    '<div class="subtitle">A local AI research agent that searches PubMed, analyzes EV abstracts, and generates structured scientific briefs.</div>',
    unsafe_allow_html=True
)

# Info cards
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="info-card">
        <h3>🔎 PubMed Search</h3>
        <p class="small-text">Finds relevant extracellular vesicle papers using a free public biomedical database.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
        <div class="info-card">
        <h3>🤖 Local LLM</h3>
        <p class="small-text">Uses Ollama locally, so no paid API subscription is required.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
        <div class="info-card">
        <h3>📄 Research Brief</h3>
        <p class="small-text">Summarizes mechanisms, cell types, molecules, evidence, and research gaps.</p>
        </div>
        """,
        unsafe_allow_html=True
    )

# Input panel
st.markdown('<div class="section-title">Run Literature Analysis</div>', unsafe_allow_html=True)

with st.container(border=True):
    topic = st.text_input(
        "Research topic",
        placeholder="Example: endothelial inflammation, macrophage activation, bacterial EVs"
    )

    max_papers = st.slider(
        "Number of papers to analyze",
        min_value=5,
        max_value=50,
        value=10,
        step=5
    )

    run_button = st.button("🚀 Run Agent", use_container_width=True)

# Run agent
if run_button:
    if not topic:
        st.warning("Please enter a topic first.")
    else:
        # Agent action log
        action_log = st.status("🤖 Agent is working...", expanded=True)

        action_log.write("🔎 Creating PubMed search query...")
        action_log.write("📚 Searching PubMed for relevant papers...")
        action_log.write("📄 Retrieving abstracts and metadata...")
        action_log.write("🧠 Sending abstracts to local LLM for analysis...")

        with st.spinner("Running EV Literature Agent..."):
            result, papers = run_ev_literature_agent(topic, max_papers)

        action_log.write("✅ Research brief generated.")
        action_log.update(label="✅ Agent completed the workflow", state="complete")

        papers_df = pd.DataFrame(papers)

        # Metrics row
        st.markdown("## 📊 Research Overview")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric("Papers analyzed", len(papers))

        with col2:
            if not papers_df.empty and "journal" in papers_df.columns:
                st.metric("Journals", papers_df["journal"].nunique())
            else:
                st.metric("Journals", 0)

        with col3:
            if not papers_df.empty and "year" in papers_df.columns:
                st.metric("Year range", f"{papers_df['year'].min()}–{papers_df['year'].max()}")
            else:
                st.metric("Year range", "N/A")

        # Tabs
        tab1, tab2, tab3 = st.tabs([
            "🤖 Research Brief",
            "📚 Papers Used",
            "🧭 Agent Workflow"
        ])

        with tab1:
            st.markdown("### 🤖 Agent Research Brief")

            with st.container(border=True):
                st.markdown(
                    f"""
                    <div style="
                    font-size:22px;
                    line-height:1.8;
                    ">
                    {result}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

        with tab2:
            st.markdown("### 📚 Papers Used")

            if papers_df.empty:
                st.info("No papers found.")
            else:
                for _, paper in papers_df.iterrows():
                    with st.container(border=True):
                        st.markdown(f"#### [{paper['title']}]({paper['link']})")
                        st.caption(f"{paper['journal']} • {paper['year']} • PMID: {paper['pmid']}")

        with tab3:
            st.markdown("### 🧭 Agent Workflow")

            st.markdown(
                """
                ✅ User entered a research topic  
                ✅ Agent created an EV-focused PubMed query  
                ✅ PubMed tool retrieved paper metadata and abstracts  
                ✅ Local LLM analyzed the scientific evidence  
                ✅ Agent generated a structured research brief  
                ✅ Papers were linked back to PubMed for verification  
                """
            )