import streamlit as st
import requests
import time
import os

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(
    page_title="StratusAI ",
    page_icon="📊",
    layout="wide"
)

st.markdown("""
<style>
    @keyframes aurora {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    .stApp {
        background: linear-gradient(
            -45deg,
            #0f0f1a,
            #0d1b2a,
            #1a1a2e,
            #0a192f,
            #112240
        );
        background-size: 600% 600%;
        animation: aurora 20s ease infinite;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
    .main-title {
        font-size: 2.5rem;
        font-weight: 800;
        color: #1a1a2e;
        margin-bottom: 0.2rem;
    }
    .subtitle {
        font-size: 1rem;
        color: #666;
        margin-bottom: 2rem;
    }
    .simple-title{
        font-size:2rem;
        font-weight: 600;
        color: #666;
        margin: 4px;
    }
    .stage-badge {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        font-weight: 600;
        margin: 4px;
    }
    .report-container {
        background: #f8f9fa;
        border-left: 4px solid #2563eb;
        padding: 1.5rem;
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-title" style="text-align: center; color: #FFFFFF">📊 StratusAI </div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle" style="text-align: center; color: #FFFFFF">Multi-agent AI system that thinks like a McKinsey consultant</div>', unsafe_allow_html=True)


st.markdown('<div class="simple-title" style="text-align: center; color:#FFFFFF">Agent Pipeline</div>', unsafe_allow_html=True)
cols = st.columns(7)
stages = ["Intake", "Research", "Framework", "Options", "Critic", "Recommendation", "Report"]
for i, (col, stage) in enumerate(zip(cols, stages)):
    with col:
        st.markdown(f"**{i+1}. {stage}**")

st.divider()


st.markdown("### 📝 Describe Your Business Problem")

col1, col2 = st.columns(2)

with col1:
    problem = st.text_area(
        "Business Problem",
        placeholder="e.g. Our SaaS product has high churn rate of 8% monthly and we don't know why...",
        height=120
    )
    industry = st.text_input(
        "Industry",
        placeholder="e.g. B2B SaaS, E-commerce, Healthcare, Fintech..."
    )

with col2:
    goal = st.text_area(
        "What outcome do you want?",
        placeholder="e.g. Reduce churn to under 3% within 6 months...",
        height=120
    )
    company_size = st.selectbox(
        "Company Size",
        ["Startup (1-10)", "Small (11-50)", "Medium (51-200)", "Large (201-1000)", "Enterprise (1000+)"]
    )

st.divider()


if st.button("🚀 Run Consulting Analysis", type="primary", use_container_width=True):

    if not problem or not industry or not goal:
        st.error("Please fill in all required fields.")      
    else:     
        progress_bar = st.progress(0)
        status_text = st.empty()

        stages_display = [
            (0.14, "🔍 Intake Agent — Structuring your problem..."),
            (0.28, "🌐 Research Agent — Searching market data..."),
            (0.42, "📐 Framework Agent — Applying SWOT, Porter's Five Forces..."),
            (0.57, "💡 Options Agent — Generating strategic paths..."),
            (0.71, "⚔️ Critic Agent — Stress-testing each option..."),
            (0.85, "🎯 Recommendation Agent — Making the final call..."),
            (0.95, "📄 Report Generator — Compiling your report...")
        ]

        import threading

        result_container = {"data": None, "error": None, "done": False}

        def call_api():
            try:
                response = requests.post(
                    f"{API_URL}/consult",
                    json={
                        "problem": problem,
                        "industry": industry,
                        "company_size": company_size,
                        "goal": goal
                    },
                    timeout=300
                )
                if response.status_code == 200:
                    result_container["data"] = response.json()
                else:
                    result_container["error"] = f"API Error {response.status_code}: {response.text}"
            except Exception as e:
                result_container["error"] = str(e)
            finally:
                result_container["done"] = True

        thread = threading.Thread(target=call_api)
        thread.start()


        stage_index = 0
        while not result_container["done"]:
            if stage_index < len(stages_display):
                progress, message = stages_display[stage_index]
                progress_bar.progress(progress)
                status_text.info(message)
                stage_index += 1
            time.sleep(8)

        thread.join()

        progress_bar.progress(1.0)
        status_text.success("✅ Analysis complete!")

        if result_container["error"]:
            st.error(f"Error: {result_container['error']}")
            st.info("Make sure your FastAPI backend is running: `uvicorn backend.main:app --reload`")

        elif result_container["data"]:
            st.markdown("---")
            st.markdown("## 📋 Consulting Report")
            st.markdown(result_container["data"]["report"])

            st.download_button(
                label="⬇️ Download Report as Markdown",
                data=result_container["data"]["report"],
                file_name="consulting_report.md",
                mime="text/markdown"
            )
