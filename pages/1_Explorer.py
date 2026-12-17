import streamlit as st
import plotly.graph_objects as go
import pandas as pd
import numpy as np

st.set_page_config(
    page_title="Additifs Alimentaires",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Lato:wght@300;400;700;900&display=swap');

html, body, [class*="css"] {
    background-color: #f5f0e8 !important;
    font-family: 'Lato', sans-serif !important;
    color: #1a1a1a !important;
}
section[data-testid="stSidebar"] {
    background-color: #ede8df !important;
    border-right: 1px solid #d4cfc6 !important;
}
section[data-testid="stSidebar"] * {
    color: #333 !important;
    font-size: 0.82rem !important;
}
.stCheckbox label { font-size: 0.78rem !important; color: #555 !important; }
h1 {
    color: #1a1a1a !important;
    font-weight: 900 !important;
    letter-spacing: -1px !important;
    font-size: 2rem !important;
}
hr { border-color: #d4cfc6 !important; }

[data-testid="metric-container"] {
    background: #ede8df !important;
    border: 1px solid #d4cfc6 !important;
    border-radius: 4px !important;
    padding: 12px !important;
}
[data-testid="metric-container"] label {
    color: #999 !important;
    font-size: 0.65rem !important;
    text-transform: uppercase;
    letter-spacing: 1px;
}
[data-testid="metric-container"] [data-testid="stMetricValue"] {
    color: #c0392b !important;
    font-size: 1.6rem !important;
    font-weight: 900 !important;
}

.source-note {
    font-size: 0.65rem;
    color: #aaa;
    font-style: italic;
    margin-top: 4px;
}
.band-label {
    font-size: 0.7rem;
    color: #888;
    text-transform: uppercase;
    letter-spacing: 2px;
}
</style>
""", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════
# DATA
# ════════════════════════════════════════════════════════

DATA = [
    ("E102",        "Tartrazine",              3, "Colorant",        ["TDAH","hyperactivité","allergie","asthme"],                                              16.0),
    ("E104",        "Jaune quinoléine",         2, "Colorant",        ["hyperactivité","allergie"],                                                              3.1),
    ("E110",        "Sunset Yellow",            3, "Colorant",        ["TDAH","allergie","asthme"],                                                              10.7),
    ("E120",        "Carmin",                   1, "Colorant",        ["allergie","anaphylaxie"],                                                                2.4),
    ("E122",        "Carmoisine",               3, "Colorant",        ["TDAH","allergie","hyperactivité"],                                                       4.2),
    ("E124",        "Ponceau 4R",               3, "Colorant",        ["TDAH","allergie","hyperactivité"],                                                       3.8),
    ("E127",        "Erythrosine",              1, "Colorant",        ["troubles thyroïdiens"],                                                                  1.2),
    ("E129",        "Allura Red",               3, "Colorant",        ["TDAH","allergie","hyperactivité"],                                                       15.0),
    ("E131",        "Bleu patenté V",           2, "Colorant",        ["cancer potentiel"],                                                                      0.5),
    ("E132",        "Indigotine",               1, "Colorant",        ["allergie"],                                                                              2.1),
    ("E133",        "Bleu brillant",            1, "Colorant",        ["allergie"],                                                                              12.3),
    ("E150",        "Caramel",                  2, "Colorant",        ["inflammation","hyperactivité"],                                                          11.1),
    ("E160",        "Carotenoides",             0, "Colorant",        [],                                                                                        8.2),
    ("E171",        "Dioxyde de titane",        3, "Colorant",        ["inflammation intestinale","cancer potentiel","perturbation microbiote"],                  4.6),
    ("E202",        "Sorbate potassium",        1, "Conservateur",    ["allergie"],                                                                              5.3),
    ("E210",        "Acide benzoïque",          2, "Conservateur",    ["allergie","asthme","hyperactivité"],                                                     0.5),
    ("E211",        "Benzoate sodium",          3, "Conservateur",    ["TDAH","leucémie potentielle","allergie"],                                                8.9),
    ("E220",        "Dioxyde soufre",           2, "Conservateur",    ["asthme","allergie","troubles respiratoires"],                                            2.1),
    ("E249",        "Nitrite potassium",        3, "Conservateur",    ["cancer colorectal","cancer estomac"],                                                    0.3),
    ("E250",        "Nitrite sodium",           3, "Conservateur",    ["cancer colorectal","cancer estomac","maladies cardiovasculaires"],                       0.5),
    ("E251",        "Nitrate sodium",           3, "Conservateur",    ["cancer colorectal","cancer estomac"],                                                    0.1),
    ("E281",        "Propionate sodium",        1, "Conservateur",    ["migraines","troubles digestifs"],                                                        3.7),
    ("E300",        "Vitamine C",               0, "Antioxydant",     [],                                                                                        6.1),
    ("E306",        "Vitamine E",               0, "Antioxydant",     [],                                                                                        3.2),
    ("E310",        "Gallate propyle",          2, "Antioxydant",     ["cancer potentiel","allergie"],                                                           0.3),
    ("E320",        "BHA",                      3, "Antioxydant",     ["cancer potentiel","perturbation endocrinienne"],                                         0.5),
    ("E321",        "BHT",                      3, "Antioxydant",     ["cancer potentiel","perturbation endocrinienne"],                                         1.9),
    ("E322",        "Lecithine",                1, "Emulsifiant",     ["troubles digestifs légers"],                                                             39.1),
    ("E407",        "Carraghenane",             3, "Emulsifiant",     ["inflammation intestinale","maladie de Crohn","perturbation microbiote"],                  3.3),
    ("E433",        "Polysorbate 80",           2, "Emulsifiant",     ["inflammation intestinale","obésité","perturbation microbiote"],                           4.5),
    ("E450",        "Diphosphate",              2, "Agent levant",    ["troubles rénaux","déminéralisation osseuse","maladies cardiovasculaires"],               10.7),
    ("E471",        "Mono/diglycérides",        2, "Emulsifiant",     ["obésité","troubles métaboliques","maladies cardiovasculaires"],                          12.2),
    ("E472",        "Esters diglycérides",      2, "Emulsifiant",     ["obésité","troubles digestifs"],                                                          2.7),
    ("E476",        "Polyglycerol PR",          1, "Emulsifiant",     ["troubles hépatiques"],                                                                   1.4),
    ("E500",        "Bicarbonate sodium",       0, "Agent levant",    [],                                                                                        26.0),
    ("E412",        "Gomme de guar",            0, "Stabilisant",     [],                                                                                        4.1),
    ("E415",        "Gomme xanthane",           0, "Stabilisant",     [],                                                                                        11.8),
    ("E440",        "Pectine",                  0, "Stabilisant",     [],                                                                                        3.6),
    ("E621",        "MSG Glutamate",            3, "Exhausteur",      ["obésité","troubles métaboliques","résistance insuline"],                                  2.2),
    ("E627",        "Guanylate sodium",         1, "Exhausteur",      ["allergie","goutte"],                                                                     1.1),
    ("E635",        "Ribonucleotides",          2, "Exhausteur",      ["allergie sévère","urticaire"],                                                           0.3),
    ("E330",        "Acide citrique",           1, "Acidifiant",      ["érosion dentaire","troubles digestifs"],                                                 29.2),
    ("E331",        "Citrate sodium",           0, "Acidifiant",      [],                                                                                        8.8),
    ("E338",        "Acide phosphorique",       2, "Acidifiant",      ["déminéralisation osseuse","troubles rénaux"],                                            2.8),
    ("E341",        "Phosphate calcium",        1, "Acidifiant",      ["troubles rénaux"],                                                                       13.3),
    ("E420",        "Sorbitol",                 1, "Edulcorant",      ["troubles digestifs"],                                                                    2.3),
    ("E950",        "Acesulfame K",             1, "Edulcorant",      ["cancer potentiel"],                                                                      3.1),
    ("E951",        "Aspartame",                3, "Edulcorant",      ["troubles neurologiques","obésité paradoxale","dépression","migraines"],                   2.0),
    ("E952",        "Cyclamate",                2, "Edulcorant",      ["cancer potentiel"],                                                                      0.8),
    ("E954",        "Saccharine",               2, "Edulcorant",      ["cancer potentiel","troubles rénaux"],                                                    0.3),
    ("E955",        "Sucralose",                1, "Edulcorant",      ["troubles digestifs","perturbation microbiote"],                                          1.7),
    ("E960",        "Stevia",                   0, "Edulcorant",      [],                                                                                        1.2),
    ("HUILE_HYDRO", "Huile hydrogénée",         3, "Graisse trans",   ["maladies cardiovasculaires","AVC","obésité","diabète type 2","inflammation chronique"],  11.3),
    ("HUILE_PALME", "Huile de palme",           2, "Graisse saturée", ["maladies cardiovasculaires","obésité","cancer potentiel"],                               17.8),
    ("SIROP_GLUC",  "Sirop glucose-fructose",   3, "Sucre ajouté",    ["obésité","diabète type 2","résistance insuline","stéatose hépatique","maladies cardiovasculaires"], 16.2),
    ("SUCRE_RAF",   "Sucre raffiné",            2, "Sucre ajouté",    ["obésité","diabète type 2","caries","inflammation"],                                      70.4),
    ("DEXTROSE",    "Dextrose/Maltodextrine",   2, "Sucre ajouté",    ["obésité","diabète type 2","résistance insuline"],                                        27.4),
]

df = pd.DataFrame(DATA, columns=["code","nom","score","type","diseases","freq"])
all_diseases = sorted(set(d for row in df["diseases"] for d in row))

# ════════════════════════════════════════════════════════
# SIDEBAR
# ════════════════════════════════════════════════════════

with st.sidebar:
    st.markdown("## Filtrer par maladie")
    st.markdown(
        "<div class='source-note'>Cochez pour n'afficher que les substances associées</div>",
        unsafe_allow_html=True
    )
    st.markdown("")

    selected_diseases = []
    for disease in all_diseases:
        n = df[df["diseases"].apply(lambda d: disease in d)].shape[0]
        if st.checkbox(f"{disease}  ({n})", key=disease):
            selected_diseases.append(disease)

    st.markdown("---")
    st.markdown("## Types de substances")
    all_types = sorted(df["type"].unique())
    selected_types = []
    for t in all_types:
        if st.checkbox(t, value=True, key=f"t_{t}"):
            selected_types.append(t)

    st.markdown("---")
    st.markdown(
        "<div class='source-note'>"
        "Sources : EFSA · IARC · PubMed<br>"
        "Open Food Facts · 2 948 produits<br><br>"
        "Projet exploratoire.<br>"
        "Correlations, pas causalite."
        "</div>",
        unsafe_allow_html=True
    )

# ════════════════════════════════════════════════════════
# FILTRAGE
# ════════════════════════════════════════════════════════

df_f = df[df["type"].isin(selected_types)].copy()
if selected_diseases:
    df_f = df_f[df_f["diseases"].apply(
        lambda d: any(dis in d for dis in selected_diseases)
    )]

# ════════════════════════════════════════════════════════
# HEADER — style McCandless
# ════════════════════════════════════════════════════════

st.markdown("# Additifs alimentaires & maladies associées")
st.markdown(
    "<div style='color:#999;font-size:0.82rem;margin-bottom:4px;'>"
    "Evidence scientifique pour les substances dans les aliments ultra-transformes"
    "</div>",
    unsafe_allow_html=True
)
st.markdown(
    "<div style='color:#bbb;font-size:0.72rem;margin-bottom:20px;'>"
    "Donnees : Open Food Facts · EFSA · IARC · PubMed · "
    "2 948 produits analyses · "
    "taille = popularite · position = niveau de preuve"
    "</div>",
    unsafe_allow_html=True
)

if selected_diseases:
    st.markdown(
        f"<div style='background:#fff3f3;border-left:3px solid #c0392b;"
        f"padding:8px 14px;margin-bottom:16px;font-size:0.82rem;color:#c0392b;"
        f"border-radius:0 4px 4px 0;'>"
        f"Filtré sur : <b>{' · '.join(selected_diseases)}</b> — "
        f"{len(df_f)} substance(s) associée(s)"
        f"</div>",
        unsafe_allow_html=True
    )

c1, c2, c3, c4 = st.columns(4)
with c1:
    st.metric("SUBSTANCES", len(df_f))
with c2:
    st.metric("DANGER ETABLI", df_f[df_f["score"]==3].shape[0])
with c3:
    st.metric("MALADIES", len(selected_diseases) if selected_diseases else len(all_diseases))
with c4:
    top = df_f.nlargest(1,"freq")
    st.metric(
        "PLUS REPANDUE",
        f"{top.iloc[0]['freq']}%" if len(top) > 0 else "—",
        top.iloc[0]["nom"] if len(top) > 0 else ""
    )

st.markdown("---")

# ════════════════════════════════════════════════════════
# MCCANDLESS BUBBLE CHART
# ════════════════════════════════════════════════════════

# Couleurs style McCandless — fond creme, bulles vertes/oranges/rouges
BAND_COLORS = {
    3: ("rgba(192,57,43,0.82)",   "rgba(231,76,60,1)"),
    2: ("rgba(211,84,0,0.75)",    "rgba(230,126,34,1)"),
    1: ("rgba(180,140,0,0.70)",   "rgba(200,160,0,1)"),
    0: ("rgba(39,174,96,0.75)",   "rgba(46,204,113,1)"),
}

BAND_LABELS = {
    3: "DANGER ETABLI",
    2: "PREUVE MODEREE",
    1: "PREUVE FAIBLE",
    0: "AUCUNE PREUVE",
}

# Positions Y fixes par bande — comme McCandless
# Les bulles sont groupées dans des bandes horizontales
# avec un jitter vertical limité à l'intérieur de chaque bande

BAND_Y_CENTER = {3: 3.0, 2: 2.0, 1: 1.0, 0: 0.0}
BAND_HEIGHT   = 0.35

np.random.seed(42)

df_f = df_f.copy()

# Position X : basée sur la fréquence + bruit pour éviter superposition
# On répartit horizontalement dans chaque bande
def spread_x(group):
    n = len(group)
    if n == 0:
        return group
    # Tri par fréquence pour un placement cohérent
    group = group.sort_values("freq", ascending=False).copy()
    # Bruit horizontal proportionnel à la densité
    noise = np.random.uniform(-3, 3, n)
    group["x_pos"] = group["freq"] + noise
    group["x_pos"] = group["x_pos"].clip(lower=0.2)
    return group

frames = []
for score_val in [0, 1, 2, 3]:
    sub = df_f[df_f["score"] == score_val].copy()
    if sub.empty:
        continue
    sub = spread_x(sub)
    sub["y_pos"] = BAND_Y_CENTER[score_val] + np.random.uniform(
        -BAND_HEIGHT, BAND_HEIGHT, len(sub)
    )
    sub["size_px"] = sub["freq"].apply(lambda f: max(22, min(100, f * 2.5)))
    frames.append(sub)

if frames:
    df_plot = pd.concat(frames, ignore_index=True)
else:
    df_plot = pd.DataFrame()

fig = go.Figure()

if not df_plot.empty:
    for sv in [0, 1, 2, 3]:
        sub = df_plot[df_plot["score"] == sv]
        if sub.empty:
            continue

        fill_color, border_color = BAND_COLORS[sv]

        hover_texts = []
        for _, r in sub.iterrows():
            d_str = (
                "<br>".join([f"  - {d}" for d in r["diseases"]])
                if r["diseases"] else "  Aucune repertoriee"
            )
            hover_texts.append(
                f"<b>{r['nom']}</b><br>"
                f"<span style='color:#aaa'>{r['code']} · {r['type']}</span><br><br>"
                f"Present dans <b>{r['freq']}%</b> des produits<br><br>"
                f"<b>Maladies associees :</b><br>{d_str}"
            )

        # Taille du texte proportionnelle à la bulle
        text_sizes = sub["size_px"].apply(
            lambda s: max(7, min(13, s / 8))
        ).tolist()

        fig.add_trace(go.Scatter(
            x=sub["x_pos"],
            y=sub["y_pos"],
            mode="markers+text",
            name=BAND_LABELS[sv],
            text=sub["nom"],
            textposition="middle center",
            textfont=dict(
                size=text_sizes,
                color="rgba(255,255,255,0.95)",
                family="Lato"
            ),
            marker=dict(
                size=sub["size_px"],
                color=fill_color,
                line=dict(width=1.5, color=border_color),
                sizemode="diameter",
            ),
            hovertext=hover_texts,
            hoverinfo="text",
            hoverlabel=dict(
                bgcolor="#fff",
                bordercolor=border_color,
                font=dict(color="#1a1a1a", size=12, family="Lato")
            )
        ))

# Bandes de fond — fond légèrement coloré par zone
for sv, y_center in BAND_Y_CENTER.items():
    fill_color, _ = BAND_COLORS[sv]
    # Bande de fond très transparente
    alpha_bg = "0.04"
    color_bg = fill_color.replace("0.82","0.04").replace("0.75","0.04").replace("0.70","0.04")
    fig.add_hrect(
        y0=y_center - 0.5,
        y1=y_center + 0.5,
        fillcolor=color_bg,
        line_width=0,
    )

# Lignes de séparation entre bandes
for y_sep in [0.5, 1.5, 2.5]:
    fig.add_hline(
        y=y_sep,
        line_color="#d4cfc6",
        line_width=1,
        line_dash="solid",
        opacity=0.8
    )

fig.update_layout(
    paper_bgcolor="#f5f0e8",
    plot_bgcolor="#f5f0e8",
    height=720,
    font=dict(color="#1a1a1a", family="Lato"),
    title=None,
    xaxis=dict(
        title="frequence dans les produits (%) — taille proportionnelle a la popularite",
        gridcolor="#e8e3da",
        zeroline=False,
        color="#aaa",
        title_font=dict(size=9, color="#aaa"),
        tickfont=dict(size=9, color="#aaa"),
        showgrid=True,
        gridwidth=1,
    ),
    yaxis=dict(
        tickvals=[0, 1, 2, 3],
        ticktext=[
            "<b>AUCUNE PREUVE</b>",
            "<b>PREUVE FAIBLE</b>",
            "<b>PREUVE MODEREE</b>",
            "<b>DANGER ETABLI</b>",
        ],
        gridcolor="#e8e3da",
        zeroline=False,
        tickfont=dict(size=11, color="#555", family="Lato"),
        range=[-0.65, 3.65],
        showgrid=False,
        side="left",
    ),
    legend=dict(
        bgcolor="#f5f0e8",
        bordercolor="#d4cfc6",
        borderwidth=1,
        font=dict(size=10, color="#888"),
        orientation="h",
        y=-0.08,
        x=0
    ),
    margin=dict(l=20, r=40, t=20, b=80),
    hoverdistance=20,
)

if df_plot.empty:
    st.markdown(
        "<div style='text-align:center;padding:100px;color:#ccc;font-size:1.2rem;'>"
        "Aucune substance — modifiez les filtres"
        "</div>",
        unsafe_allow_html=True
    )
else:
    st.plotly_chart(fig, use_container_width=True)

# ════════════════════════════════════════════════════════
# LISTE DETAIL si filtre actif
# ════════════════════════════════════════════════════════

if selected_diseases and not df_f.empty:
    st.markdown("---")
    st.markdown(
        f"### Substances liées à : {' · '.join(d for d in selected_diseases)}"
    )

    for _, row in df_f.sort_values("score", ascending=False).iterrows():
        sc  = row["score"]
        col = {3:"#c0392b", 2:"#d35400", 1:"#b7950b", 0:"#1e8449"}.get(sc, "#888")
        lbl = {3:"DANGER ETABLI", 2:"PREUVE MODEREE",
               1:"PREUVE FAIBLE", 0:"AUCUNE PREUVE"}.get(sc, "")

        matching = [d for d in row["diseases"] if d in selected_diseases]
        others   = [d for d in row["diseases"] if d not in selected_diseases]

        tags = "".join([
            f"<span style='background:#fff0f0;border:1px solid {col};"
            f"border-radius:2px;padding:2px 8px;font-size:0.72rem;"
            f"color:{col};margin:2px;display:inline-block;'>{d}</span>"
            for d in matching
        ] + [
            f"<span style='background:#f5f5f5;border:1px solid #ddd;"
            f"border-radius:2px;padding:2px 8px;font-size:0.72rem;"
            f"color:#aaa;margin:2px;display:inline-block;'>{d}</span>"
            for d in others
        ])

        st.markdown(
            f"<div style='background:#fff;border-left:3px solid {col};"
            f"border-radius:0 4px 4px 0;padding:12px 16px;margin:5px 0;"
            f"display:flex;align-items:center;gap:16px;'>"
            f"<div style='min-width:90px;text-align:center;'>"
            f"<div style='font-size:1.6rem;font-weight:900;color:{col};'>{sc}</div>"
            f"<div style='font-size:0.58rem;color:{col};text-transform:uppercase;"
            f"letter-spacing:1px;'>{lbl}</div>"
            f"</div>"
            f"<div>"
            f"<div style='font-size:0.95rem;font-weight:700;color:#1a1a1a;'>"
            f"{row['nom']} "
            f"<span style='font-size:0.7rem;color:#aaa;font-weight:400;'>"
            f"({row['code']} · {row['type']})</span></div>"
            f"<div style='font-size:0.75rem;color:#aaa;margin:3px 0;'>"
            f"Present dans <b style='color:#555;'>{row['freq']}%</b> des produits</div>"
            f"<div style='margin-top:5px;'>{tags}</div>"
            f"</div></div>",
            unsafe_allow_html=True
        )

# Footer
st.markdown("---")
st.markdown(
    "<div style='font-size:0.62rem;color:#ccc;text-align:center;padding:8px;'>"
    "Donnees : Open Food Facts (ODbL) · EFSA · IARC · PubMed — "
    "Projet exploratoire — Correlations, pas causalite — "
    "Inspire de David McCandless / Information Is Beautiful"
    "</div>",
    unsafe_allow_html=True
)
