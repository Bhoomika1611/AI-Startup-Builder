import streamlit as st
from crew_setup import product_crew

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Startup Builder",
    page_icon="🚀",
    layout="wide"
)

# ---------------- SAFE OUTPUT FUNCTION ----------------
def get_text(output):
    """
    Extract clean text from CrewAI TaskOutput
    """
    try:
        # CrewAI v0.30+
        if hasattr(output, "raw"):
            return output.raw

        # older versions
        if hasattr(output, "output"):
            return output.output

        return str(output)

    except:
        return str(output)


# ---------------- UI STYLE ----------------
st.markdown("""
<style>
.stApp{
background: linear-gradient(135deg,#0f2027,#203a43,#2c5364);
color:white;
}

.title{
text-align:center;
font-size:55px;
font-weight:700;
background: linear-gradient(90deg,#00c6ff,#0072ff);
-webkit-background-clip:text;
-webkit-text-fill-color:transparent;
}

.subtitle{
text-align:center;
font-size:20px;
color:#d1d1d1;
margin-bottom:30px;
}

.agent-card{
background:#0b0b0b;
padding:25px;
border-radius:15px;
border:1px solid #333;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ----------------
st.markdown('<h1 class="title">🚀 AI Startup Builder</h1>', unsafe_allow_html=True)

st.markdown(
'<p class="subtitle">Multi-Agent AI system that analyzes startup ideas and builds product strategies</p>',
unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------
st.sidebar.title("⚙️ Startup Settings")

startup_type = st.sidebar.selectbox(
    "Startup Category",
    ["AI Startup","Fintech","HealthTech","EdTech","SaaS","E-commerce"]
)

stage = st.sidebar.selectbox(
    "Startup Stage",
    ["Idea Stage","Prototype","MVP","Scaling"]
)

st.sidebar.markdown("---")

st.sidebar.info("""
AI Agents Used

📊 Market Oracle  
🧩 Feature Architect  
⚙️ Tech Stack Architect  
📅 Product Strategist
""")

# ---------------- USER INPUT ----------------
st.markdown("### 💡 Enter Your Startup Idea")

idea = st.text_input(
    "Example: AI watch that helps college students manage study time"
)

generate = st.button("🚀 Generate Startup Plan")

# ---------------- WORKFLOW ----------------
st.markdown("### 🤖 AI Agent Workflow")

st.write("""
Startup Idea  
⬇  
📊 Market Oracle  
⬇  
🧩 Feature Architect  
⬇  
⚙️ Tech Stack Architect  
⬇  
📅 Product Strategist
""")

# ---------------- RUN CREW ----------------
if generate and idea:

    with st.spinner("🤖 AI agents are analyzing your startup idea..."):

        prompt = f"""
Startup Category: {startup_type}
Startup Stage: {stage}

Startup Idea:
{idea}
"""

        result = product_crew.kickoff(inputs={"idea": prompt})

        outputs = result.tasks_output

        market_output = get_text(outputs[0]) if len(outputs) > 0 else ""
        feature_output = get_text(outputs[1]) if len(outputs) > 1 else ""
        tech_output = get_text(outputs[2]) if len(outputs) > 2 else ""
        strategy_output = get_text(outputs[3]) if len(outputs) > 3 else ""

    st.markdown("---")
    st.header("📊 AI Startup Analysis")

    tab1, tab2, tab3, tab4 = st.tabs([
        "📊 Market Analysis",
        "🧩 Product Features",
        "⚙️ Tech Stack",
        "📅 Product Roadmap"
    ])

    with tab1:
        st.markdown(f'<div class="agent-card">{market_output}</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown(f'<div class="agent-card">{feature_output}</div>', unsafe_allow_html=True)

    with tab3:
        st.markdown(f'<div class="agent-card">{tech_output}</div>', unsafe_allow_html=True)

    with tab4:
        st.markdown(f'<div class="agent-card">{strategy_output}</div>', unsafe_allow_html=True)

    # ---------------- DOWNLOAD ----------------
    report = f"""
MARKET ANALYSIS
{market_output}

FEATURES
{feature_output}

TECH STACK
{tech_output}

ROADMAP
{strategy_output}
"""

    st.download_button(
        label="📥 Download Startup Plan",
        data=report,
        file_name="startup_plan.txt",
        mime="text/plain"
    )

# ---------------- FOOTER ----------------
st.markdown("---")

st.markdown("""
<center>

⚡ Built with **CrewAI + Groq + RAG + Streamlit**

AI Multi-Agent Startup Builder

</center>
""", unsafe_allow_html=True)
