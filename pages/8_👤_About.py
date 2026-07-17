import streamlit as st
from config import Theme, ABOUT_LINKS, SKILLS, ROLES, AppConfig
from utils.theme import page_header, divider
from utils.components import glass_card, badge, glow_button_html


def main():
    page_header("About the Developer", "BEHIND WIFI SECURITY LAB PRO", "👤")

    # ===== HERO CARD =====
    c1, c2 = st.columns([1, 1.6])
    with c1:
        st.markdown("""
        <div class="glass-card content-z" style="text-align:center; padding:30px;">
            <div style="width:130px; height:130px; margin:0 auto 16px;
                        border-radius:50%;
                        background:linear-gradient(135deg,#00F5FF,#8A2EFF);
                        display:flex; align-items:center; justify-content:center;
                        font-size:3.2rem; font-weight:900;
                        box-shadow:0 0 40px rgba(0,245,255,0.5);
                        animation: floating 5s ease-in-out infinite;">
                MD
            </div>
            <div style="font-family:'Orbitron'; font-size:1.4rem;
                        background:linear-gradient(135deg,#00F5FF,#8A2EFF);
                        -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                        letter-spacing:1px;">Muhammad Dawood</div>
            <div style="font-size:.8rem; color:#8A9BB8; margin-top:6px;
                        letter-spacing:1.5px;">📍 Karachi, Pakistan</div>
            <div style="margin-top:14px;">
                <span class="badge" style="background:#00F5FF22; color:#00F5FF;
                            border:1px solid #00F5FF66;">AI ENGINEER</span>
                &nbsp;
                <span class="badge" style="background:#8A2EFF22; color:#8A2EFF;
                            border:1px solid #8A2EFF66;">CYBER ENTHUSIAST</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        glass_card("""
        <div style="font-family:'Orbitron'; color:#00F5FF; font-size:.85rem;
                    letter-spacing:1.5px; margin-bottom:10px;">🎯 MISSION</div>
        <p style="font-size:.92rem; line-height:1.7; color:#E6F1FF;">
            Building AI-powered educational tools for learning, research, and
            ethical cybersecurity. WiFi Security Lab Pro is part of a broader
            mission to democratize access to professional-grade defensive
            security knowledge — making enterprise concepts approachable for
            students, developers, and IT professionals alike.
        </p>
        <div style="margin-top:18px;">
            <div style="font-family:'Orbitron'; color:#8A2EFF; font-size:.85rem;
                        letter-spacing:1.5px; margin-bottom:8px;">🎭 ROLES</div>
            <div style="display:flex; flex-wrap:wrap; gap:6px;">
                """ + "".join(f'<span class="badge" style="background:rgba(0,245,255,0.08); color:#00F5FF; border:1px solid rgba(0,245,255,0.3);">{r}</span>' for r in ROLES) + """
            </div>
        </div>
        """)

    divider()

    # ===== SKILLS =====
    st.markdown("### 🛠 Technical Skills")
    skill_cols = st.columns(6)
    skill_colors = ["#00F5FF", "#8A2EFF", "#00FF88", "#FFB000", "#FF3B3B", "#00F5FF"]
    for i, skill in enumerate(SKILLS):
        col = skill_cols[i % 6]
        col.markdown(f"""
        <div class="glass-card content-z" style="text-align:center; padding:14px 8px;">
            <div style="font-size:.78rem; color:{skill_colors[i%6]};
                        font-family:'Orbitron'; letter-spacing:0.5px;">{skill}</div>
        </div>
        """, unsafe_allow_html=True)

    divider()

    # ===== CONNECT =====
    st.markdown("### 🌐 Connect")
    btn_cols = st.columns(4)
    with btn_cols[0]:
        st.markdown(glow_button_html("🐙 GitHub", ABOUT_LINKS["GitHub"], "#00F5FF"),
                    unsafe_allow_html=True)
    with btn_cols[1]:
        st.markdown(glow_button_html("💼 LinkedIn", ABOUT_LINKS["LinkedIn"], "#8A2EFF"),
                    unsafe_allow_html=True)
    with btn_cols[2]:
        st.markdown(glow_button_html("📧 Email", ABOUT_LINKS["Email"], "#00FF88"),
                    unsafe_allow_html=True)
    with btn_cols[3]:
        st.markdown(glow_button_html("🌐 Portfolio", ABOUT_LINKS["Portfolio"], "#FFB000"),
                    unsafe_allow_html=True)

    divider()

    # ===== TECH STACK =====
    st.markdown("### ⚙️ Tech Stack Behind This App")
    stack = ["Python", "Streamlit", "Pandas", "NumPy", "Plotly", "Altair",
             "pywifi", "psutil", "HTML5", "CSS3", "JavaScript", "Canvas API",
             "Custom CSS", "Streamlit Components"]
    st.markdown(
        '<div style="display:flex; flex-wrap:wrap; gap:8px;">' +
        "".join(f'<span class="badge" style="background:rgba(138,46,255,0.12); color:#8A2EFF; border:1px solid rgba(138,46,255,0.35); padding:6px 14px;">{s}</span>' for s in stack) +
        '</div>',
        unsafe_allow_html=True
    )

    divider()

    # ===== ETHICS REMINDER =====
    st.markdown(f"""
    <div class="glass-card content-z" style="border-color:rgba(0,255,136,0.3);
                background:linear-gradient(145deg, rgba(0,255,136,0.06), rgba(5,8,22,0.6));">
        <div style="font-family:'Orbitron'; color:#00FF88; font-size:.85rem;
                    letter-spacing:1.5px; margin-bottom:8px;">🤝 ETHICS & RESPONSIBILITY</div>
        <p style="font-size:.88rem; line-height:1.6;">
            WiFi Security Lab Pro v{AppConfig.VERSION} is committed to ethical
            security education. The platform never recovers, cracks, guesses,
            extracts, displays, or bypasses Wi-Fi passwords. All scanning
            features surface only publicly broadcast beacon information. Use
            this tool only on networks you own or have explicit authorization
            to analyze.
        </p>
        <p style="font-size:.8rem; color:#8A9BB8; margin-top:10px;">
            © {st.session_state.get('year', 2025)} Muhammad Dawood · Karachi, Pakistan · Built with Streamlit
        </p>
    </div>
    """, unsafe_allow_html=True)