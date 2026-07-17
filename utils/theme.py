"""
Theme Manager — Cyberpunk glassmorphism, aurora background,
particles, animated grid, custom components styling.
"""
import streamlit as st
from config import Theme, AppConfig


def inject_theme() -> None:
    """Inject the master cyberpunk stylesheet."""
    st.markdown(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Inter:wght@300;400;500;600;700&display=swap');

    :root {{
        --bg: {Theme.BG};
        --bg-alt: {Theme.BG_ALT};
        --surface: {Theme.SURFACE};
        --primary: {Theme.PRIMARY};
        --secondary: {Theme.SECONDARY};
        --accent: {Theme.ACCENT};
        --warning: {Theme.WARNING};
        --danger: {Theme.DANGER};
        --text: {Theme.TEXT};
        --muted: {Theme.MUTED};
        --border: {Theme.BORDER};
    }}

    /* ===== AURORA BACKGROUND ===== */
    .stApp {{
        background: {Theme.BG};
        background-image:
            radial-gradient(ellipse 80% 60% at 15% 10%, rgba(0,245,255,0.12), transparent 60%),
            radial-gradient(ellipse 70% 60% at 90% 20%, rgba(138,46,255,0.14), transparent 60%),
            radial-gradient(ellipse 90% 70% at 50% 100%, rgba(0,255,136,0.08), transparent 60%);
        background-attachment: fixed;
        color: {Theme.TEXT};
        font-family: 'Inter', sans-serif;
    }}

    /* Animated aurora layer */
    .stApp::before {{
        content: "";
        position: fixed;
        inset: 0;
        z-index: 0;
        pointer-events: none;
        background:
            radial-gradient(circle at 20% 30%, rgba(0,245,255,0.10), transparent 40%),
            radial-gradient(circle at 80% 70%, rgba(138,46,255,0.12), transparent 45%);
        animation: auroraShift 18s ease-in-out infinite alternate;
    }}
    @keyframes auroraShift {{
        0%   {{ transform: translate3d(0,0,0) scale(1); opacity:.7; }}
        50%  {{ transform: translate3d(-2%,2%,0) scale(1.05); opacity:1; }}
        100% {{ transform: translate3d(2%,-2%,0) scale(1); opacity:.8; }}
    }}

    /* Cyber grid floor */
    .stApp::after {{
        content: "";
        position: fixed;
        left: 0; right: 0; bottom: 0;
        height: 45vh;
        z-index: 0;
        pointer-events: none;
        background-image:
            linear-gradient(rgba(0,245,255,0.06) 1px, transparent 1px),
            linear-gradient(90deg, rgba(0,245,255,0.06) 1px, transparent 1px);
        background-size: 60px 60px;
        transform: perspective(500px) rotateX(60deg);
        transform-origin: bottom;
        mask-image: linear-gradient(to top, rgba(0,0,0,1), transparent 80%);
        -webkit-mask-image: linear-gradient(to top, rgba(0,0,0,1), transparent 80%);
        animation: gridMove 8s linear infinite;
    }}
    @keyframes gridMove {{
        0%   {{ background-position: 0 0; }}
        100% {{ background-position: 0 60px; }}
    }}

    /* ===== GLOBAL TEXT / HEADERS ===== */
    h1, h2, h3, h4 {{
        font-family: 'Orbitron', sans-serif !important;
        background: linear-gradient(135deg, {Theme.PRIMARY}, {Theme.SECONDARY});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        letter-spacing: 0.5px;
    }}
    p, span, li, label, div {{
        color: {Theme.TEXT} !important;
    }}

    /* ===== SIDEBAR ===== */
    section[data-testid="stSidebar"] {{
        background: rgba(10, 15, 36, 0.72) !important;
        backdrop-filter: blur(22px) saturate(160%);
        -webkit-backdrop-filter: blur(22px) saturate(160%);
        border-right: 1px solid {Theme.BORDER} !important;
        box-shadow: 8px 0 40px rgba(0,245,255,0.05);
    }}
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2 {{
        text-shadow: 0 0 18px rgba(0,245,255,0.5);
    }}

    /* ===== GLASS CARD ===== */
    .glass-card {{
        background: linear-gradient(145deg, rgba(14,20,48,0.78), rgba(10,15,36,0.55));
        backdrop-filter: blur(18px) saturate(150%);
        -webkit-backdrop-filter: blur(18px) saturate(150%);
        border: 1px solid {Theme.BORDER};
        border-radius: 18px;
        padding: 22px 24px;
        box-shadow:
            0 8px 32px rgba(0,0,0,0.45),
            inset 0 1px 0 rgba(255,255,255,0.04);
        position: relative;
        overflow: hidden;
        transition: transform .35s cubic-bezier(.2,.8,.2,1), box-shadow .35s;
    }}
    .glass-card::before {{
        content: "";
        position: absolute;
        inset: 0;
        padding: 1px;
        border-radius: 18px;
        background: linear-gradient(135deg, {Theme.PRIMARY}, transparent 30%, {Theme.SECONDARY} 90%);
        -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0);
        -webkit-mask-composite: xor;
        mask-composite: exclude;
        opacity: .35;
        pointer-events: none;
    }}
    .glass-card:hover {{
        transform: translateY(-6px);
        box-shadow:
            0 18px 48px rgba(0,245,255,0.18),
            0 0 0 1px rgba(0,245,255,0.25);
    }}

    /* ===== METRIC CARD ===== */
    .metric-card {{
        background: linear-gradient(145deg, rgba(14,20,48,0.85), rgba(10,15,36,0.6));
        border: 1px solid {Theme.BORDER};
        border-radius: 16px;
        padding: 18px 20px;
        text-align: center;
        position: relative;
        overflow: hidden;
        transition: all .35s;
    }}
    .metric-card::after {{
        content:"";
        position:absolute;
        top:-50%; left:-50%;
        width:200%; height:200%;
        background: conic-gradient(from 0deg, transparent, {Theme.PRIMARY}33, transparent 40%);
        animation: spin 6s linear infinite;
        opacity:0;
        transition: opacity .4s;
    }}
    .metric-card:hover::after {{ opacity:1; }}
    .metric-card:hover {{ transform: translateY(-4px) scale(1.02); }}
    @keyframes spin {{ to {{ transform: rotate(360deg); }} }}

    .metric-value {{
        font-family:'Orbitron', sans-serif;
        font-size: 2.1rem;
        font-weight: 800;
        background: linear-gradient(135deg, {Theme.PRIMARY}, {Theme.ACCENT});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 22px rgba(0,245,255,0.25);
    }}
    .metric-label {{
        font-size: .72rem;
        letter-spacing: 2.5px;
        text-transform: uppercase;
        color: {Theme.MUTED};
        margin-top: 6px;
    }}

    /* ===== BUTTONS ===== */
    .stButton > button, .stDownloadButton > button {{
        background: linear-gradient(135deg, rgba(0,245,255,0.12), rgba(138,46,255,0.18)) !important;
        color: {Theme.PRIMARY} !important;
        border: 1px solid {Theme.BORDER} !important;
        border-radius: 12px !important;
        font-family:'Orbitron', sans-serif !important;
        font-weight: 600;
        letter-spacing: 1px;
        padding: 10px 22px !important;
        transition: all .3s !important;
        backdrop-filter: blur(10px);
        text-transform: uppercase;
        font-size: .8rem;
    }}
    .stButton > button:hover, .stDownloadButton > button:hover {{
        background: linear-gradient(135deg, rgba(0,245,255,0.25), rgba(138,46,255,0.35)) !important;
        box-shadow: 0 0 22px rgba(0,245,255,0.45) !important;
        transform: translateY(-2px);
        color: {Theme.TEXT} !important;
    }}

    /* ===== INPUTS ===== */
    .stTextInput > div > input,
    .stSelectbox > div > div,
    .stMultiSelect > div > div {{
        background: rgba(10,15,36,0.7) !important;
        border: 1px solid {Theme.BORDER} !important;
        border-radius: 10px !important;
        color: {Theme.TEXT} !important;
        backdrop-filter: blur(10px);
    }}

    /* ===== DATAFRAMES / TABLES ===== */
    .stDataFrame, .stTable {{
        background: rgba(10,15,36,0.55) !important;
        border: 1px solid {Theme.BORDER};
        border-radius: 12px;
        overflow: hidden;
    }}
    table {{
        border-collapse: collapse;
    }}
    thead tr {{
        background: linear-gradient(135deg, rgba(0,245,255,0.10), rgba(138,46,255,0.10)) !important;
    }}
    th {{
        font-family:'Orbitron', sans-serif !important;
        font-size: .72rem !important;
        letter-spacing: 1.2px;
        color: {Theme.PRIMARY} !important;
        text-transform: uppercase;
    }}
    tbody tr:hover {{
        background: rgba(0,245,255,0.06) !important;
    }}

    /* ===== TABS ===== */
    .stTabs [data-baseweb="tab-list"] {{
        gap: 6px;
        background: rgba(10,15,36,0.55);
        padding: 6px;
        border-radius: 14px;
        border: 1px solid {Theme.BORDER};
    }}
    .stTabs [data-baseweb="tab"] {{
        border-radius: 10px;
        color: {Theme.MUTED};
        font-family:'Orbitron', sans-serif;
        font-size: .78rem;
        letter-spacing: 1px;
        padding: 8px 18px;
    }}
    .stTabs [aria-selected="true"] {{
        background: linear-gradient(135deg, {Theme.PRIMARY}22, {Theme.SECONDARY}22) !important;
        color: {Theme.PRIMARY} !important;
        box-shadow: 0 0 16px rgba(0,245,255,0.25);
    }}

    /* ===== EXPANDERS ===== */
    .streamlit-expanderHeader {{
        background: linear-gradient(135deg, rgba(0,245,255,0.08), rgba(138,46,255,0.08)) !important;
        border-radius: 12px !important;
        font-family:'Orbitron', sans-serif;
        font-size: .9rem;
    }}

    /* ===== SCROLLBAR ===== */
    ::-webkit-scrollbar {{ width: 10px; height: 10px; }}
    ::-webkit-scrollbar-track {{ background: {Theme.BG}; }}
    ::-webkit-scrollbar-thumb {{
        background: linear-gradient(180deg, {Theme.PRIMARY}, {Theme.SECONDARY});
        border-radius: 10px;
    }}

    /* ===== FLOATING ANIMATION ===== */
    .float {{ animation: floating 6s ease-in-out infinite; }}
    @keyframes floating {{
        0%,100% {{ transform: translateY(0); }}
        50% {{ transform: translateY(-12px); }}
    }}

    .glow-text {{
        text-shadow: 0 0 12px {Theme.PRIMARY}, 0 0 24px {Theme.PRIMARY}55;
    }}

    .pulse-glow {{
        animation: pulseGlow 2.4s ease-in-out infinite;
    }}
    @keyframes pulseGlow {{
        0%,100% {{ box-shadow: 0 0 0 0 rgba(0,245,255,0.35); }}
        50% {{ box-shadow: 0 0 24px 6px rgba(0,245,255,0.18); }}
    }}

    .divider {{
        height: 1px;
        background: linear-gradient(90deg, transparent, {Theme.PRIMARY}, {Theme.SECONDARY}, transparent);
        margin: 28px 0;
        opacity: .6;
    }}

    .badge {{
        display:inline-block;
        padding: 4px 12px;
        border-radius: 999px;
        font-size: .68rem;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        font-family:'Orbitron', sans-serif;
        font-weight: 600;
    }}

    /* Hide streamlit branding */
    #MainMenu {{ visibility: hidden; }}
    footer {{ visibility: hidden; }}
    header[data-testid="stHeader"] {{ background: transparent; }}

    /* Particle canvas */
    #cyber-particles {{
        position: fixed;
        top:0; left:0;
        width: 100%; height: 100%;
        z-index: 0;
        pointer-events: none;
    }}

    /* Section title */
    .section-title {{
        font-family:'Orbitron', sans-serif;
        font-size: 1.6rem;
        font-weight: 700;
        background: linear-gradient(135deg, {Theme.PRIMARY}, {Theme.SECONDARY});
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: 1.5px;
        margin-bottom: 4px;
    }}
    .section-sub {{
        font-size: .82rem;
        color: {Theme.MUTED};
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 18px;
    }}

    .content-z {{ position: relative; z-index: 1; }}
    </style>
    """, unsafe_allow_html=True)


def inject_particles() -> None:
    """Live particle universe canvas behind the app."""
    st.markdown("""
    <canvas id="cyber-particles"></canvas>
    <script>
    (function() {
        const canvas = document.getElementById('cyber-particles');
        if (!canvas) return;
        const ctx = canvas.getContext('2d');
        let w, h, particles;
        function resize() {
            w = canvas.width = window.innerWidth;
            h = canvas.height = window.innerHeight;
        }
        function init() {
            particles = [];
            const count = Math.min(110, Math.floor(w * h / 18000));
            for (let i = 0; i < count; i++) {
                particles.push({
                    x: Math.random() * w,
                    y: Math.random() * h,
                    vx: (Math.random() - 0.5) * 0.4,
                    vy: (Math.random() - 0.5) * 0.4,
                    r: Math.random() * 1.8 + 0.4,
                    c: Math.random() > 0.5 ? '0,245,255' : '138,46,255'
                });
            }
        }
        function draw() {
            ctx.clearRect(0, 0, w, h);
            for (let i = 0; i < particles.length; i++) {
                const p = particles[i];
                p.x += p.vx; p.y += p.vy;
                if (p.x < 0 || p.x > w) p.vx *= -1;
                if (p.y < 0 || p.y > h) p.vy *= -1;
                ctx.beginPath();
                ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
                ctx.fillStyle = `rgba(${p.c},0.85)`;
                ctx.shadowBlur = 10;
                ctx.shadowColor = `rgba(${p.c},0.9)`;
                ctx.fill();
                // connect lines
                for (let j = i + 1; j < particles.length; j++) {
                    const q = particles[j];
                    const dx = p.x - q.x, dy = p.y - q.y;
                    const dist = Math.sqrt(dx*dx + dy*dy);
                    if (dist < 130) {
                        ctx.beginPath();
                        ctx.strokeStyle = `rgba(0,245,255,${0.12 * (1 - dist/130)})`;
                        ctx.lineWidth = 0.6;
                        ctx.moveTo(p.x, p.y);
                        ctx.lineTo(q.x, q.y);
                        ctx.stroke();
                    }
                }
            }
            requestAnimationFrame(draw);
        }
        window.addEventListener('resize', () => { resize(); init(); });
        resize(); init(); draw();
    })();
    </script>
    """, unsafe_allow_html=True)


def page_header(title: str, subtitle: str, icon: str = "📡") -> None:
    """Standard page header with glowing icon and gradient title."""
    st.markdown(f"""
    <div class="content-z" style="padding: 18px 0 8px 0;">
        <div style="display:flex; align-items:center; gap:14px;">
            <div style="font-size: 2.4rem; filter: drop-shadow(0 0 14px rgba(0,245,255,0.6));"
                 class="float">{icon}</div>
            <div>
                <div class="section-title" style="font-size: 1.9rem;">{title}</div>
                <div class="section-sub">{subtitle}</div>
            </div>
        </div>
        <div class="divider"></div>
    </div>
    """, unsafe_allow_html=True)


def divider() -> None:
    """Renders a standard gradient divider line."""
    st.markdown('<div class="divider content-z"></div>', unsafe_allow_html=True)