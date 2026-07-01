# frontend/app.py
import sys
import os

# Dynamic Path Correction: Force python to look one folder up at the project root directory
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
import pandas as pd
import plotly.express as px
from backend.analysis_engine import StrategicAnalysisEngine

st.set_page_config(page_title="SWOT + PESTEL Intelligence Hub", layout="wide")
engine = StrategicAnalysisEngine()

st.title("🗜️ SWOT + PESTEL (PASTEL) Strategic Multimedia Dashboard")
st.markdown("---")

# Setup Input Control Side Panel
st.sidebar.header("🏢 Target Corporate Parameters")
company = st.sidebar.text_input("Company Name", value="Tesla")
industry = st.sidebar.text_input("Industry Sector", value="Electric Vehicles & Clean Energy")

if st.sidebar.button("⚙️ Execute Multi-Layered Strategic Audit", use_container_width=True):
    with st.spinner("Compiling macro-environmental variables and running linguistic index mapping..."):
        
        # Pull business data insights from core engine modules
        data = engine.generate_swot_pestel(company, industry)
        metrics = engine.calculate_risk_profile(data)
        
        # Row 1: KPI Telemetry Badges & Visual Charting
        c1, c2, c3 = st.columns([1, 1, 2])
        c1.metric("Opportunity Index Score", f"{metrics['opportunity_index']}%")
        c2.metric("Threat/Risk Weight", f"{metrics['risk_index']}%")
        c3.info(f"💡 **Core Strategic Outlook:** Systems evaluated as **{metrics['strategic_outlook']}**.")
        
        st.markdown("---")
        
        # Row 2: Render Visual Plotly Risk Charts Side-by-Side
        col_chart1, col_chart2 = st.columns(2)
        
        with col_chart1:
            chart_data = pd.DataFrame({
                "Parameter": ["Opportunity Balance", "Risk Weight"],
                "Percentage": [metrics["opportunity_index"], metrics["risk_index"]]
            })
            fig_pie = px.pie(chart_data, values="Percentage", names="Parameter", title="Strategic Macro Balance Matrix", hole=0.4)
            st.plotly_chart(fig_pie, use_container_width=True)
            
        with col_chart2:
            # Gauge the number of structural factors found per environmental class
            counts = {k.upper(): len(v) for k, v in data.items()}
            df_bar = pd.DataFrame(list(counts.items()), columns=["Factor Core Domain", "Captured Variables Count"])
            fig_bar = px.bar(df_bar, x="Factor Core Domain", y="Captured Variables Count", title="Macro Vector Density Index", color="Factor Core Domain")
            st.plotly_chart(fig_bar, use_container_width=True)

        st.markdown("---")
        
        # Row 3: Standard Visual 4-Quadrant SWOT Matrix Layout Block
        st.header("🧩 1. Internal & External SWOT Matrix Grid")
        s_col1, s_col2 = st.columns(2)
        
        with s_col1:
            st.success(f"💪 **Strengths (Internal Assets)**")
            for item in data.get("strengths", ["Standard strength profiles active"]):
                st.write(f"• {item}")
                
            st.info(f"🔮 **Opportunities (External Growth)**")
            for item in data.get("opportunities", ["Market scaling opportunities active"]):
                st.write(f"• {item}")
                
        with s_col2:
            st.warning(f"⚠️ **Weaknesses (Internal Barriers)**")
            for item in data.get("weaknesses", ["Operational limitations tracking active"]):
                st.write(f"• {item}")
                
            st.error(f"🚨 **Threats (External Hazards)**")
            for item in data.get("threats", ["Competitive environmental pressures active"]):
                st.write(f"• {item}")

        st.markdown("---")
        
        # Row 4: Expandable PESTEL (PASTEL) Macro Variable Cascade Layout
        st.header("🌐 2. PESTEL Macro-Environmental Audit Tracks")
        
        p_tabs = st.tabs(["Political", "Economic", "Social", "Technological", "Environmental", "Legal"])
        
        keys = ["political", "economic", "social", "technological", "environmental", "legal"]
        for i, key in enumerate(keys):
            with p_tabs[i]:
                st.subheader(f"Analyzing {key.capitalize()} Boundary Parameters")
                for item in data.get(key, ["Macro profile metric tracking active"]):
                    st.write(f"👉 {item}")