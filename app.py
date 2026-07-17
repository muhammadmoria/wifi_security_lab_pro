"""
██ WiFi Security Lab Pro ██
Main entry — sidebar navigation, theme boot, security notice.
"""
import streamlit as st
from config import AppConfig, Theme
from utils.theme import inject_theme, inject_particles
from utils.components import section_title, divider, badge

st.set_page_config(
    page_title=f"{AppConfig.TITLE} — Wireless Cyber Education",
    page_icon=AppConfig.ICON,
    layout=AppConfig.LAYOUT,
    initial_sidebar_state="expanded"
)

inject_theme()
inject_particles()

# ===== SIDEBAR =====
with st.sidebar:
    st.markdown(f"""
    <div style="text-align:center; padding: 14px 0 20px 0;">
        <div style="font-size:2.6rem;" class="float">🛡️</div>
        <h2 style="margin:6px 0 2px 0; font-size:1.15rem;">WiFi Security Lab</h2>
        <div style="color:{Theme.PRIMARY}; font-family:'Orbitron',sans-serif;
                    font-size:.85rem; letter-spacing:3px;">PRO</div>
        <div style="font-size:.7rem; color:{Theme.MUTED}; margin-top:8px;">
            v{AppConfig.VERSION} · Educational Build
        </div>
    </div>
    <div class="divider"></div>
    """, unsafe_allow_html=True)

    st.markdown("#### Navigation")
    st.markdown("""
    <style>
    .stSidebar [data-testid="stSidebarNav"] { display: none; }
    </style>
    """, unsafe_allow_html=True)

    nav = st.radio(
        "Choose a module",
        ["🏠 Home", "📡 Scan", "📊 Analytics", "⚠️ Risk Analysis",
         "📚 Learning Center", "⚡ Attack Education",
         "🛡️ Best Practices", "👤 About"],
        label_visibility="collapsed"
    )

    divider()

    st.markdown(f"""
    <div class="glass-card" style="padding:14px 16px;">
        <div style="font-family:'Orbitron',sans-serif; font-size:.75rem;
                    color:{Theme.WARNING}; letter-spacing:1.5px; margin-bottom:6px;">
            ⚠ ETHICAL USE ONLY
        </div>
        <div style="font-size:.74rem; color:{Theme.MUTED}; line-height:1.5;">
            This platform is for cybersecurity education & defensive
            awareness only. It never recovers, cracks, guesses, or displays
            Wi-Fi passwords.
        </div>
    </div>
    """, unsafe_allow_html=True)

# ===== ROUTER =====
if nav.startswith("🏠") or nav == "Home":
    __import__("pages.1_🏠_Home", fromlist=["main"]).main()
elif nav.startswith("📡"):
    __import__("pages.2_📡_Scan", fromlist=["main"]).main()
elif nav.startswith("📊"):
    __import__("pages.3_📊_Analytics", fromlist=["main"]).main()
elif nav.startswith("⚠"):
    __import__("pages.4_⚠️_Risk_Analysis", fromlist=["main"]).main()
elif nav.startswith("📚"):
    __import__("pages.5_📚_Learning_Center", fromlist=["main"]).main()
elif nav.startswith("⚡"):
    __import__("pages.6_⚡_Attack_Education", fromlist=["main"]).main()
elif nav.startswith("🛡️"):
    __import__("pages.7_🛡️_Best_Practices", fromlist=["main"]).main()
elif nav.startswith("👤"):
    __import__("pages.8_👤_About", fromlist=["main"]).main()