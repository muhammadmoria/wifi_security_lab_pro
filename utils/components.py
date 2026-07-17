"""Reusable UI components — glass cards, metrics, counters, buttons."""
import streamlit as st
from config import Theme


def glass_card(content_html: str, key: str = "") -> None:
    st.markdown(
        f'<div class="glass-card content-z" key="{key}">{content_html}</div>',
        unsafe_allow_html=True
    )


def metric_card(value: str, label: str, color: str = Theme.PRIMARY) -> str:
    return f"""
    <div class="metric-card content-z">
        <div class="metric-value" style="background:linear-gradient(135deg,{color},#fff);
            -webkit-background-clip:text; -webkit-text-fill-color:transparent;">
            {value}
        </div>
        <div class="metric-label">{label}</div>
    </div>
    """


def section_title(title: str, subtitle: str = "") -> None:
    sub_html = f'<div class="section-sub">{subtitle}</div>' if subtitle else ""
    st.markdown(
        f'<div class="content-z"><div class="section-title">{title}</div>{sub_html}</div>',
        unsafe_allow_html=True
    )


def divider() -> None:
    st.markdown('<div class="divider content-z"></div>', unsafe_allow_html=True)


def animated_counter(target: int, label: str, color: str = Theme.PRIMARY, suffix: str = "") -> str:
    """Returns HTML for a JS-animated counter (renders on the page)."""
    return f"""
    <div class="metric-card content-z">
        <div class="counter" data-target="{target}"
             style="font-family:'Orbitron',sans-serif; font-size:2.1rem; font-weight:800;
                    color:{color}; text-shadow:0 0 18px {color}55;">0{suffix}</div>
        <div class="metric-label">{label}</div>
    </div>
    <script>
    (function() {{
        const el = document.querySelectorAll('.counter');
        el.forEach(c => {{
            if (c.dataset.animated) return;
            c.dataset.animated = "1";
            const target = parseInt(c.dataset.target);
            let cur = 0;
            const step = Math.max(1, Math.floor(target / 60));
            const t = setInterval(() => {{
                cur += step;
                if (cur >= target) {{ cur = target; clearInterval(t); }}
                c.innerText = cur.toLocaleString() + '{suffix}';
            }}, 24);
        }});
    }})();
    </script>
    """


def feature_card(icon: str, title: str, desc: str, color: str = Theme.PRIMARY) -> str:
    return f"""
    <div class="glass-card content-z" style="height:100%;">
        <div style="font-size:2.2rem; margin-bottom:10px;
                    filter:drop-shadow(0 0 12px {color}88);">{icon}</div>
        <div style="font-family:'Orbitron',sans-serif; font-size:1.05rem;
                    color:{color}; margin-bottom:6px; letter-spacing:1px;">{title}</div>
        <div style="font-size:.86rem; color:{Theme.MUTED}; line-height:1.55;">{desc}</div>
    </div>
    """


def glow_button_html(label: str, url: str, color: str = Theme.PRIMARY) -> str:
    return f"""
    <a href="{url}" target="_blank" rel="noopener"
       style="display:inline-block; padding:11px 22px; border-radius:12px;
              background:linear-gradient(135deg,{color}22,{color}08);
              border:1px solid {color}55; color:{color} !important;
              font-family:'Orbitron',sans-serif; font-size:.78rem;
              letter-spacing:1.5px; text-transform:uppercase;
              text-decoration:none; transition:all .3s;
              box-shadow:0 0 18px {color}22;"
       onmouseover="this.style.boxShadow='0 0 28px {color}77'; this.style.transform='translateY(-2px)';"
       onmouseout="this.style.boxShadow='0 0 18px {color}22'; this.style.transform='translateY(0)';">
       {label}
    </a>
    """


def badge(text: str, color: str = Theme.PRIMARY) -> str:
    return f"""<span class="badge" style="background:{color}22; color:{color};
        border:1px solid {color}66;">{text}</span>"""