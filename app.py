# app.py
# Merch Niche Finder PRO — Streamlit SaaS-style app
# Run with: streamlit run app.py

import streamlit as st
import time
import math
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# =========================
# CONFIG
# =========================
st.set_page_config(
    page_title="Merch Niche Finder PRO",
    page_icon="📊",
    layout="wide"
)

# =========================
# STYLE (CSS premium + loader)
# =========================
def set_style():
    st.markdown("""
    <style>
    .stApp {
        background-color: #0e1117;
        color: #e0e0e0;
        font-family: 'Segoe UI', system-ui, -apple-system, Roboto, Arial, sans-serif;
    }
    .big-title {
        font-size: 42px;
        font-weight: 800;
        color: #ff9900;
        text-align: center;
        margin: 10px 0 20px 0;
        letter-spacing: 0.5px;
    }
    .sub-caption {
        text-align: center;
        color: #b0b0b0;
        margin-bottom: 10px;
    }
    .card {
        background: linear-gradient(145deg, #1c1c1c, #2a2a2a);
        padding: 20px;
        border-radius: 14px;
        box-shadow: 0px 4px 12px rgba(0,0,0,0.5);
        margin-bottom: 20px;
        border: 1px solid #2b2b2b;
    }
    .stButton > button {
        background-color: #ff9900 !important;
        color: #111 !important;
        border-radius: 8px;
        font-weight: 700;
        border: none;
        transition: 0.25s;
    }
    .stButton > button:hover {
        background-color: #ffaa33 !important;
        transform: translateY(-1px);
        box-shadow: 0 6px 16px rgba(255,153,0,0.25);
    }
    .loader {
      border: 8px solid #f3f3f3;
      border-top: 8px solid #ff9900;
      border-radius: 50%;
      width: 64px;
      height: 64px;
      animation: spin 0.9s linear infinite;
      margin: 24px auto;
    }
    @keyframes spin {
      0% { transform: rotate(0deg); }
      100% { transform: rotate(360deg); }
    }
    .brand {
        display:flex; align-items:center; justify-content:center; gap:10px;
        margin-top: 6px; margin-bottom: 18px;
    }
    .brand-logo {
        width: 28px; height: 28px; border-radius: 6px; background:#ff9900;
        display:flex; align-items:center; justify-content:center; color:#111; font-weight:800;
    }
    .brand-text {
        color:#ff9900; font-weight:700; letter-spacing:0.4px;
    }
    </style>
    """, unsafe_allow_html=True)

set_style()

# =========================
# SPLASH SCREEN (design vedette)
# =========================
def splash_screen():
    st.markdown('<div class="big-title">🚀 Merch Niche Finder PRO</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-caption">Outil premium d’analyse de niches Merch by Amazon</div>', unsafe_allow_html=True)
    st.markdown('<div class="brand"><div class="brand-logo">M</div><div class="brand-text">Merch Suite</div></div>', unsafe_allow_html=True)
    st.markdown('<div class="loader"></div>', unsafe_allow_html=True)
    with st.spinner("Chargement du design vedette…"):
        time.sleep(2)
    st.success("✨ Bienvenue !")

if "splash_done" not in st.session_state:
    splash_screen()
    st.session_state["splash_done"] = True

# =========================
# TOP DASHBOARD METRICS
# =========================
def top_metrics():
    col1, col2, col3, col4 = st.columns(4)
    col1.metric("🔎 Niches analysées", "128")
    col2.metric("🔥 Niches gagnantes", "41")
    col3.metric("⚔️ Concurrence moyenne", "Moyenne")
    col4.metric("📈 Opportunité moyenne", "79/100")
    st.divider()

st.markdown('<div class="big-title">🚀 Merch Niche Finder PRO</div>', unsafe_allow_html=True)
st.caption("Interface SaaS moderne — comparatifs visuels, scoring automatique, et export des résultats.")
top_metrics()

# =========================
# SIDEBAR NAVIGATION
# =========================
mode = st.sidebar.radio(
    "📌 Menu",
    ["🔎 Keyword Research", "📊 Analyse de niche", "🧲 Suggestions", "🏆 Comparatif multi-niches"]
)

# =========================
# SESSION STATE
# =========================
if "history" not in st.session_state:
    st.session_state["history"] = []

# =========================
# LOGIC HELPERS
# =========================
def normalize(metric: str, val: float) -> int:
    if metric == "Concurrence":
        return max(0, 100 - (int(val) // 100))
    return int(min(100, max(0, val)))

def keyword_research(keyword: str):
    # Simple heuristic for demo purposes
    results = len(keyword) * 900 + np.random.randint(500, 2000)
    volume = int(math.log(results + 1) * 10000)
    competition = "Faible" if results < 2000 else "Moyenne" if results < 6000 else "Élevée"
    score = min(100, int((volume / (results + 1)) * 10))
    return results, volume, competition, score

def niche_scores(niche: str):
    # Demo scoring based on string length/words
    competition = len(niche) * 1200
    demand = max(10, 100 - len(niche) * 2)
    profit = min(100, len(niche) * 6)
    seo = 100 if len(niche.split()) >= 3 else 60
    inv_comp = max(10, 100 - competition // 100)
    score = int((demand + profit + seo + inv_comp) / 4)
    return competition, demand, profit, seo, score

def notation(score: int) -> str:
    if score >= 80:
        return "⭐⭐⭐ Excellent"
    elif score >= 60:
        return "⭐⭐ Bon"
    elif score >= 40:
        return "⭐ Moyen"
    else:
        return "❌ Faible"

# =========================
# CHARTS
# =========================
def radar_chart_multi(metrics, niches_data: dict):
    N = len(metrics)
    angles = np.linspace(0, 2*np.pi, N, endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(7,7), subplot_kw=dict(polar=True))
    colors = ["#ff9900", "#33ccff", "#66ff66", "#ff66cc", "#ffd166", "#06d6a0"]

    for i, (niche, values) in enumerate(niches_data.items()):
        normalized = [normalize(metrics[j], values[j]) for j in range(N)]
        normalized += normalized[:1]
        ax.plot(angles, normalized, color=colors[i % len(colors)], linewidth=2, label=niche)
        ax.fill(angles, normalized, color=colors[i % len(colors)], alpha=0.25)

    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(metrics, color="white", fontsize=12)
    ax.set_yticks([20, 40, 60, 80, 100])
    ax.set_yticklabels(["20", "40", "60", "80", "100"], color="gray")
    ax.grid(color="gray", linestyle="--", linewidth=0.7)
    ax.legend(loc="upper right", bbox_to_anchor=(1.2, 1.1))
    return fig

def comparatif_table(metrics, niches_data: dict) -> pd.DataFrame:
    table_data = {}
    for niche, values in niches_data.items():
        normalized_vals = [normalize(metrics[i], values[i]) for i in range(len(metrics))]
        table_data[niche] = normalized_vals
    df = pd.DataFrame(table_data, index=metrics)
    return df

def add_scores_notes_badges(df: pd.DataFrame) -> pd.DataFrame:
    scores = {niche: int(df[niche].mean()) for niche in df.columns}
    notes = {niche: notation(score) for niche, score in scores.items()}
    sorted_niches = sorted(scores.items(), key=lambda x: x[1], reverse=True)

    badges = {}
    for i, (niche, _) in enumerate(sorted_niches):
        if i == 0:
            badges[niche] = "🥇"
        elif i == 1:
            badges[niche] = "🥈"
        elif i == 2:
            badges[niche] = "🥉"
        else:
            badges[niche] = ""

    df.loc["Score global"] = scores
    df.loc["Notation"] = notes
    df.loc["Badge"] = badges
    df = df[[n for n, _ in sorted_niches]]
    return df

# =========================
# VIEWS
# =========================
if mode == "🔎 Keyword Research":
    st.subheader("🔎 Recherche de mots-clés")
    keyword = st.text_input("Mot-clé Merch", "funny cat shirt")

    colA, colB = st.columns([1, 1])
    with colA:
        if st.button("Analyser le mot-clé"):
            with st.spinner("Analyse en cours…"):
                time.sleep(0.8)
            results, volume, competition, score = keyword_research(keyword)

            st.markdown(f"""
            <div class="card">
            <b>Résultats Amazon :</b> {results}<br>
            <b>Volume estimé :</b> {volume}<br>
            <b>Concurrence :</b> {competition}<br>
            <b>Score opportunité :</b> {score}/100
            </div>
            """, unsafe_allow_html=True)

            if score >= 70:
                st.success("✅ Bonne niche Merch")
            elif score >= 40:
                st.warning("⚠️ Niche moyenne")
            else:
                st.error("❌ Trop concurrentielle")

            st.session_state["history"].append({
                "keyword": keyword,
                "results": results,
                "volume": volume,
                "competition": competition,
                "score": score
            })

    with colB:
        if st.session_state["history"]:
            st.markdown("### 📜 Historique des recherches")
            df_hist = pd.DataFrame(st.session_state["history"])
            st.dataframe(df_hist, use_container_width=True)
            csv = df_hist.to_csv(index=False).encode("utf-8")
            st.download_button("⬇️ Exporter l'historique (CSV)", csv, "historique_keywords.csv", "text/csv")

elif mode == "📊 Analyse de niche":
    st.subheader("📊 Analyse complète de niche")
    niche = st.text_input("Niche Merch", "funny cats")

    if st.button("Analyser la niche"):
        with st.spinner("Calcul des métriques…"):
            time.sleep(0.8)
        competition, demand, profit, seo, score = niche_scores(niche)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("📦 Concurrence", competition)
        col2.metric("📈 Demande", f"{demand}/100")
        col3.metric("💰 Profit", f"{profit}/100")
        col4.metric("🔎 SEO", f"{seo}/100")

        st.progress(score)
        st.markdown(f"### 🔥 Score global : **{score}/100**")

        if score >= 75:
            st.success("✅ Niche EXCELLENTE")
        elif score >= 50:
            st.warning("⚠️ Niche exploitable")
        else:
            st.error("❌ Niche à éviter")

elif mode == "🧲 Suggestions":
    st.subheader("🧲 Suggestions automatiques")
    base = st.text_input("Mot-clé principal", "cat shirt")

    if st.button("Générer"):
        with st.spinner("Génération des suggestions…"):
            time.sleep(0.6)
        suggestions = [
            f"funny {base}",
            f"{base} gift",
            f"{base} for men",
            f"{base} for women",
            f"cute {base}",
            f"vintage {base}",
            f"retro {base}",
            f"minimalist {base}",
        ]
        st.markdown("### ✨ Idées de mots-clés")
        for s in suggestions:
            st.markdown(f"👉 **{s}**")
        df_sugg = pd.DataFrame({"suggestions": suggestions})
        csv = df_sugg.to_csv(index=False).encode("utf-8")
        st.download_button("⬇️ Exporter les suggestions (CSV)", csv, "suggestions.csv", "text/csv")
        st.success("Suggestions générées")

elif mode == "🏆 Comparatif multi-niches":
    st.subheader("🏆 Comparatif multi-niches")
    metrics = ["Concurrence", "Demande", "Profit", "SEO"]

    # Demo dataset — replace with your computed values
    niches_data = {
        "Funny Cats": [2500, 70, 80, 100],
        "Vintage Dogs": [1800, 60, 75, 90],
        "Gaming Meme": [3000, 85, 95, 80],
        "Space Nerd": [2200, 65, 88, 92],
    }

    # Filtrage interactif
    st.markdown("### 🎛️ Sélection des niches")
    selected = []
    cols = st.columns(4)
    for i, niche in enumerate(list(niches_data.keys())):
        if cols[i % 4].checkbox(niche, value=True):
            selected.append(niche)
    filtered = {n: niches_data[n] for n in selected}

    if not filtered:
        st.warning("⚠️ Veuillez sélectionner au moins une niche.")
    else:
        # Radar chart
        st.pyplot(radar_chart_multi(metrics, filtered))

        # Tableau comparatif + scores + badges
        df = comparatif_table(metrics, filtered)
        df_full = add_scores_notes_badges(df.copy())
        st.markdown("### 📊 Tableau comparatif (normalisé 0–100, trié, badges)")
        st.dataframe(df_full.style.highlight_max(axis=1, color="#ff9900"), use_container_width=True)

        # Export CSV
        csv = df_full.to_csv().encode("utf-8")
        st.download_button("⬇️ Exporter le comparatif (CSV)", csv, "comparatif_niches.csv", "text/csv")

        # Filtre avancé (score global > seuil)
        st.markdown("### 🧰 Filtres avancés")
        seuil = st.slider("Afficher uniquement les niches avec score global ≥", 0, 100, 70)
        # Extraire la ligne "Score global" pour filtrer
        score_row = df_full.loc["Score global"].to_dict()
        keep = [n for n, s in score_row.items() if isinstance(s, (int, float)) and s >= seuil]
        df_filtered = df_full[keep] if keep else pd.DataFrame()
        if keep:
            st.success(f"Niches conservées (score ≥ {seuil}) : {', '.join(keep)}")
            st.dataframe(df_filtered.style.highlight_max(axis=1, color="#ff9900"), use_container_width=True)
        else:
            st.info("Aucune niche ne dépasse le seuil sélectionné.")

# =========================
# FOOTER
# =========================
st.divider()
st.caption("© Merch Suite — Interface inspirée des outils SaaS premium. Démo éducative.")
