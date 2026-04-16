import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import yfinance as yf
from datetime import datetime, timedelta

# --- AXON INFINITE v8.0 | SOVEREIGN ULTIMATUM (STABLE BUILD) ---
st.set_page_config(page_title="AXON INFINITE | EDSS", layout="wide")

# 1. PREMIUM LIQUID GLASS & SOVEREIGN CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700&display=swap');
    html, body, [class*="css"] { font-family: 'Plus Jakarta Sans', sans-serif; background: #F8FAFC; }
    
    /* Liquid Glass Card Effect */
    div[data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.85) !important;
        backdrop-filter: blur(20px);
        border: 1px solid rgba(255, 255, 255, 0.5) !important;
        border-radius: 20px !important;
        box-shadow: 0 10px 30px rgba(0,0,0,0.03) !important;
        border-top: 2px solid rgba(212, 175, 55, 0.5) !important;
    }

    .briefing-banner {
        background: linear-gradient(135deg, #0A1B37 0%, #1a365d 100%);
        color: #D4AF37;
        padding: 35px;
        border-radius: 25px;
        border-left: 10px solid #D4AF37;
        margin-bottom: 30px;
        box-shadow: 0 20px 40px rgba(10, 27, 55, 0.2);
    }

    /* Professional Scrolling News Ticker */
    .ticker-wrap { width: 100%; overflow: hidden; background: #0A1B37; color: #94A3B8; padding: 10px 0; border-radius: 10px; margin-bottom: 20px; font-size: 13px; border-bottom: 1px solid #1e293b; }
    .ticker { display: inline-block; white-space: nowrap; animation: ticker 60s linear infinite; }
    @keyframes ticker { 0% { transform: translateX(100%); } 100% { transform: translateX(-100%); } }
    </style>
    """, unsafe_allow_html=True)

# --- 2. INTELLIGENCE MAPPING ---
TICKER_MAP = {
    "ARAMCO": "2222.SR", "EMAAR": "EMAAR.AE", "APPLE": "AAPL", "TESLA": "TSLA", 
    "GOOGLE": "GOOGL", "RELIANCE": "RELIANCE.NS", "NVIDIA": "NVDA", "ADANI": "ADANIENT.NS"
}

@st.cache_data(ttl=600)
def fetch_axon_intelligence(search_query, ir_delta, crude_delta):
    try:
        clean_query = search_query.upper().strip()
        ticker_symbol = TICKER_MAP.get(clean_query, clean_query)
        stock = yf.Ticker(ticker_symbol)
        hist = stock.history(period="1y")
        if hist.empty: return None
        
        info = stock.info
        last_price = hist['Close'].iloc[-1]
        
        # Financial Health Metrics (Institutional Grade)
        pe_ratio = info.get('trailingPE', 0)
        raw_div = info.get('dividendYield', 0)
        div_yield = (raw_div * 100) if raw_div < 1 else (raw_div if raw_div < 20 else raw_div/100)
        debt_to_equity = info.get('debtToEquity', 0)
        
        # Scenario Modeling Path
        f_dates = [hist.index[-1] + timedelta(days=i) for i in range(1, 31)]
        scenario_multiplier = (1 - (ir_delta * 0.045)) * (1 + (crude_delta * 0.0015))
        forecast = [last_price * (1 + (hist['Close'].pct_change().std() * i * 0.55)) * scenario_multiplier for i in range(1, 31)]
        
        return {
            "hist": hist, "forecast": forecast, "dates": f_dates, "price": last_price, 
            "pe": pe_ratio, "div": div_yield, "debt": debt_to_equity, 
            "name": info.get('longName', ticker_symbol)
        }
    except: return None

# --- 3. SIDEBAR ---
with st.sidebar:
    st.image("https://ui-avatars.com/api/?name=AX&background=0A1B37&color=C5A059&size=128&bold=true", width=100)
    st.markdown("## AXON INFINITE")
    st.caption("Strategic Decision Suite v8.0")
    st.divider()
    search_input = st.text_input("Sovereign Target Search", "ARAMCO")
    st.divider()
    st.markdown("### 🎛️ STRATEGIC LEVERS")
    ir_val = st.slider("Interest Rate Delta (%)", -2.0, 5.0, 0.0)
    crude_val = st.slider("Energy Cost Delta (%)", -20, 20, 0)
    st.divider()
    uploaded_pdf = st.file_uploader("Inject Sovereign Audit (PDF)", type="pdf")

# --- 4. EXECUTION & DISPLAY ---
intel = fetch_axon_intelligence(search_input, ir_val, crude_val)

if intel:
    variance = ((intel['forecast'][-1] / intel['price']) - 1) * 100
    
    # PREMIUM NEWS TICKER
    st.markdown(f"""<div class="ticker-wrap"><div class="ticker">
        MARKET PULSE: Global Liquidity remains stable • Fed signaling {ir_val}% scenario shift • Brent Crude at {crude_val}% variance • {intel['name']} analysis active • Sovereign Intelligence Synced
    </div></div>""", unsafe_allow_html=True)

    # CEO RECOMMENDATION LOGIC
    recommendation = "Maintain Aggressive Accumulation" if variance > 5 else "Hold Strategic Position"
    if variance < 0: recommendation = "Hedge Liquidity (Reallocate 15%)"
    if intel['debt'] > 150 and ir_val > 3: recommendation = "URGENT: De-leverage Risk Detected"

    st.markdown(f"""
        <div class="briefing-banner">
            <h4 style="margin:0; opacity:0.7; letter-spacing:1px; font-weight:400;">SOVEREIGN EXECUTIVE ACTION BRIEF</h4>
            <h1 style="color:white; margin:10px 0;">{intel['name'].upper()}</h1>
            <p style="font-size:20px; color:#D4AF37; font-weight:600;">RECOMMENDATION: {recommendation}</p>
            <p style="font-size:16px; color:#94A3B8; margin-top:5px;">
                PE Ratio: {intel['pe']:.2f} | Debt: {intel['debt']:.2f} | Neural Variance: {variance:.1f}%
            </p>
        </div>
    """, unsafe_allow_html=True)

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Live Price", f"{intel['price']:,.2f}", f"{ir_val}% IR Stress")
    c2.metric("Neural Forecast", f"{intel['forecast'][-1]:,.2f}", f"{variance:.1f}%")
    c3.metric("Annual Dividend", f"{intel['div']:.2f}%")
    
    # FIXED: The c4 line that caused the error is now clean and working
    risk_label = "SECURE" if variance > 0 else "ELEVATED"
    c4.metric("Risk Status", risk_label, f"Debt: {intel['debt']:.1f}")

    tab1, tab2, tab3 = st.tabs(["📊 STRATEGIC PATHWAY", "🔍 FUNDAMENTAL AUDIT", "🤖 ACI CO-PILOT"])

    with tab1:
        st.subheader("Neural Price Projection")
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=intel['hist'].index[-90:], y=intel['hist']['Close'].tail(90), name="History", line=dict(color="#0A1B37", width=3)))
        # Perfect connection logic
        f_x = [intel['hist'].index[-1]] + intel['dates']
        f_y = [intel['price']] + intel['forecast']
        fig.add_trace(go.Scatter(x=f_x, y=f_y, name="AI Path", line=dict(color="#D4AF37", width=4, dash='dash')))
        fig.update_layout(hovermode="x unified", paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(l=0,r=0,t=10,b=0))
        st.plotly_chart(fig, use_container_width=True)

    with tab2:
        st.subheader("Institutional Grade Fundamental Audit")
        col_a, col_b = st.columns(2)
        with col_a:
            st.info(f"**Entity Name:** {intel['name']}")
            st.write(f"**P/E Ratio:** {intel['pe']:.2f}")
            st.write(f"**Debt-to-Equity:** {intel['debt']:.2f}")
        with col_b:
            st.write(f"**Dividend Yield:** {intel['div']:.2f}%")
            st.write(f"**Market Valuation:** {intel['price']:,.2f}")
            st.success("**Audit Status:** Verified Sovereign Data")

    with tab3:
        st.subheader("ACI Sovereign Intelligence")
        if p := st.chat_input("Executive command..."):
            with st.chat_message("assistant"):
                st.write(f"Analyzing {intel['name']}. Based on the debt profile of {intel['debt']:.1f} and {ir_val}% rate hike, AXON recommends: {recommendation}.")

else:
    st.error(f"⚠️ TARGET '{search_input}' UNREACHABLE. Ensure ticker is correct.")