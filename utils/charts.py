"""Plotly chart factory — premium cyberpunk styling."""
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from config import Theme


_LAYOUT = dict(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=Theme.MUTED, family="Inter"),
    margin=dict(l=20, r=20, t=40, b=20),
)


def _apply(fig: go.Figure) -> go.Figure:
    fig.update_layout(**_LAYOUT)
    fig.update_xaxes(gridcolor="rgba(0,245,255,0.06)", zerolinecolor="rgba(0,245,255,0.08)")
    fig.update_yaxes(gridcolor="rgba(0,245,255,0.06)", zerolinecolor="rgba(0,245,255,0.08)")
    return fig


def _hex_to_rgba(hex_color: str, alpha: float = 1.0) -> str:
    """Converts a 6-digit hex color to an rgba string."""
    hex_color = hex_color.lstrip('#')
    if len(hex_color) == 6:
        r = int(hex_color[0:2], 16)
        g = int(hex_color[2:4], 16)
        b = int(hex_color[4:6], 16)
        return f"rgba({r},{g},{b},{alpha})"
    return hex_color


def signal_gauge(avg_rssi: int) -> go.Figure:
    pct = max(0, min(100, 2 * (avg_rssi + 100)))
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pct,
        number={"suffix": "%", "font": {"color": Theme.PRIMARY, "size": 32}},
        title={"text": "Avg Signal Quality", "font": {"color": Theme.MUTED, "size": 13}},
        gauge=dict(
            axis=dict(range=[0, 100], tickcolor=Theme.MUTED),
            bar=dict(color=Theme.PRIMARY),
            bgcolor="rgba(0,0,0,0.2)",
            borderwidth=1,
            bordercolor=Theme.BORDER,
            steps=[
                dict(range=[0, 33], color="rgba(255,59,59,0.18)"),
                dict(range=[33, 66], color="rgba(255,176,0,0.18)"),
                dict(range=[66, 100], color="rgba(0,255,136,0.18)"),
            ],
            threshold=dict(line=dict(color=Theme.ACCENT, width=3),
                           thickness=0.85, value=pct)
        )
    ))
    return _apply(fig)


def channel_distribution(df: pd.DataFrame) -> go.Figure:
    counts = df.groupby(["frequency", "channel"]).size().reset_index(name="count")
    fig = px.bar(
        counts, x="channel", y="count", color="frequency",
        color_discrete_map={"2.4 GHz": Theme.PRIMARY, "5 GHz": Theme.SECONDARY, "6 GHz": Theme.ACCENT},
        template="plotly_dark"
    )
    fig.update_traces(marker_line_width=0, opacity=0.92)
    fig.update_layout(title="Channel Congestion Map", **_LAYOUT)
    return _apply(fig)


def frequency_pie(df: pd.DataFrame) -> go.Figure:
    counts = df["frequency"].value_counts().reset_index()
    counts.columns = ["band", "count"]
    fig = go.Figure(go.Pie(
        labels=counts["band"], values=counts["count"],
        hole=0.62,
        marker=dict(colors=[Theme.PRIMARY, Theme.SECONDARY, Theme.ACCENT],
                    line=dict(color="rgba(5,8,22,0.8)", width=2)),
        textfont=dict(color="white")
    ))
    fig.update_layout(title="Frequency Band Usage", **_LAYOUT)
    return _apply(fig)


def rssi_line(df: pd.DataFrame) -> go.Figure:
    sorted_df = df.sort_values("rssi").reset_index(drop=True)
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=sorted_df.index, y=sorted_df["rssi"],
        mode="lines+markers",
        line=dict(color=Theme.PRIMARY, width=2.5,
                  shape="spline", smoothing=1.2),
        marker=dict(size=7, color=Theme.ACCENT,
                    line=dict(color="white", width=1)),
        fill="tozeroy",
        fillgradient=dict(colorscale=[Theme.SECONDARY, "rgba(0,0,0,0)"]),
    ))
    fig.update_layout(title="RSSI Distribution (sorted)", **_LAYOUT,
                      yaxis=dict(title="dBm"))
    return _apply(fig)


def vendor_treemap(df: pd.DataFrame) -> go.Figure:
    counts = df["vendor"].value_counts().reset_index()
    counts.columns = ["vendor", "count"]
    fig = px.treemap(counts, path=["vendor"], values="count",
                     color="count",
                     color_continuous_scale=[Theme.SECONDARY, Theme.PRIMARY, Theme.ACCENT])
    # Fix: Merge margin into _LAYOUT copy to avoid duplicate keyword argument
    layout_copy = _LAYOUT.copy()
    layout_copy["margin"] = dict(l=0, r=0, t=40, b=0)
    fig.update_layout(title="Vendor Distribution", **layout_copy)
    return fig


def security_radar(df: pd.DataFrame) -> go.Figure:
    sec_counts = df["security"].value_counts().reset_index()
    sec_counts.columns = ["security", "count"]
    cats = sec_counts["security"].tolist()
    vals = sec_counts["count"].tolist()
    fig = go.Figure(go.Scatterpolar(
        r=vals + [vals[0] if vals else 0],
        theta=cats + ([cats[0]] if cats else [""]),
        fill="toself",
        fillcolor=f"rgba(0,245,255,0.18)",
        line=dict(color=Theme.PRIMARY, width=2.5)
    ))
    fig.update_layout(
        title="Security Protocol Radar",
        polar=dict(
            bgcolor="rgba(0,0,0,0)",
            radialaxis=dict(visible=True, color=Theme.MUTED, gridcolor="rgba(0,245,255,0.1)"),
            angularaxis=dict(color=Theme.MUTED, gridcolor="rgba(0,245,255,0.1)")
        ),
        **{k: v for k, v in _LAYOUT.items() if k not in ["xaxis", "yaxis"]}
    )
    return fig


def risk_heatmap(df: pd.DataFrame) -> go.Figure:
    pivot = df.pivot_table(index="frequency", columns="security",
                            values="rssi", aggfunc="count", fill_value=0)
    fig = go.Figure(go.Heatmap(
        z=pivot.values,
        x=pivot.columns, y=pivot.index,
        colorscale=[[0, "rgba(5,8,22,0.6)"], [0.5, Theme.SECONDARY], [1, Theme.PRIMARY]],
        colorbar=dict(outlinewidth=0, tickcolor=Theme.MUTED)
    ))
    fig.update_layout(title="Risk Heatmap (Frequency × Security)", **_LAYOUT)
    return _apply(fig)


def signal_area(df: pd.DataFrame) -> go.Figure:
    fig = go.Figure()
    for band, color in [("2.4 GHz", Theme.PRIMARY), ("5 GHz", Theme.SECONDARY), ("6 GHz", Theme.ACCENT)]:
        sub = df[df["frequency"] == band].sort_values("rssi")
        if sub.empty: continue
        
        # Convert hex to rgba with 0.25 opacity for fillcolor
        fill_color = _hex_to_rgba(color, 0.25)
        
        fig.add_trace(go.Scatter(
            x=sub["ssid"], y=sub["signal_pct"],
            mode="lines", name=band, stackgroup="one",
            line=dict(color=color, width=0), 
            fillcolor=fill_color
        ))
    fig.update_layout(title="Signal Strength by Band (stacked)", **_LAYOUT)
    fig.update_xaxes(tickangle=-45)
    return _apply(fig)