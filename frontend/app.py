import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '..', '.env'))

API_URL = os.getenv("API_URL", "http://127.0.0.1:8000")

st.set_page_config(page_title="EchoVerse", page_icon="📖", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=DM+Mono:wght@300;400&display=swap');

[data-testid="stAppViewContainer"] { background: #0a0907; }
[data-testid="stSidebar"] { background: #110f0c !important; border-right: 1px solid #2a2420; }

h1 { font-family: 'Playfair Display', serif !important; color: #e8b84a !important; }
h2, h3 { font-family: 'Playfair Display', serif !important; color: #c8952a !important; }

.chapter-box {
    background: #1a1714;
    border: 1px solid #c8952a;
    border-left: 4px solid #c8952a;
    padding: 28px 32px;
    margin: 12px 0 20px;
    font-family: 'Playfair Display', serif;
    font-size: 17px;
    line-height: 1.9;
    color: #ccc5b5;
    border-radius: 0;
}

.meta-row {
    background: #0f0e0c;
    border: 1px solid #2a2420;
    padding: 12px 18px;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: #7a736a;
    margin-bottom: 8px;
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
}

.score-row {
    background: #141210;
    border: 1px solid #2a2420;
    padding: 14px 18px;
    margin-bottom: 16px;
}

.approved { color: #7ec87a; font-weight: bold; }
.revised  { color: #e8b84a; font-weight: bold; }

div[data-testid="stButton"] > button {
    background: transparent;
    border: 1px solid #c8952a;
    color: #c8952a;
    font-family: 'DM Mono', monospace;
    letter-spacing: 1px;
    transition: all 0.2s;
}
div[data-testid="stButton"] > button:hover {
    background: #c8952a;
    color: #0a0907;
}
</style>
""", unsafe_allow_html=True)

# ── Session state ──
for k, v in [("history", []), ("choice", None), ("profile", None), ("chapter_titles", [])]:
    if k not in st.session_state:
        st.session_state[k] = v

# ── Sidebar ──
st.sidebar.markdown("# 📖 EchoVerse")
st.sidebar.markdown("*Your AI-Personalized Story Universe*")
st.sidebar.markdown("---")

name      = st.sidebar.text_input("Your Name", placeholder="e.g. Arjun Mehta")
traits    = st.sidebar.text_input("Personality Traits", placeholder="curious, introverted, determined")
interests = st.sidebar.text_input("Interests", placeholder="astronomy, cryptography, old libraries")
mood      = st.sidebar.text_area("How are you feeling today?", placeholder="I feel restless tonight, like something important is just out of reach...", height=100)

if st.sidebar.button("✦ Begin My Story", use_container_width=True):
    if not all([name, traits, interests, mood]):
        st.sidebar.error("Please fill in all fields.")
    else:
        st.session_state.profile = {
            "name": name,
            "traits": [t.strip() for t in traits.split(",") if t.strip()],
            "interests": [i.strip() for i in interests.split(",") if i.strip()],
            "mood": mood,
        }
        st.session_state.history = []
        st.session_state.choice = None

st.sidebar.markdown("---")

# Scheduler / health status
try:
    h = requests.get(f"{API_URL}/health", timeout=2).json()
    sched = h.get("scheduler_running", False)
    st.sidebar.markdown(f"{'🟢' if sched else '🔴'} **Weekly scheduler {'ON' if sched else 'OFF'}**")
    st.sidebar.caption("Chapters auto-generate weekly for all registered users.")
except Exception:
    st.sidebar.markdown("⚪ API not reachable")

# Registered users
try:
    users = requests.get(f"{API_URL}/users", timeout=2).json()
    if users:
        st.sidebar.markdown(f"**{len(users)} registered user(s)**")
except Exception:
    pass

# ── Main ──
st.markdown("# EchoVerse")
st.markdown("*A living novel that evolves with you — chapter by chapter, week by week.*")
st.divider()

# Chapter history tabs
if st.session_state.history:
    tab_labels = [f"Chapter {item['chapter']}" for item in st.session_state.history]
    tabs = st.tabs(tab_labels)

    for tab, item in zip(tabs, st.session_state.history):
        with tab:
            meta = item.get("meta", {})
            sentiment = meta.get("sentiment", {})
            style = meta.get("style", {})
            iterations = meta.get("critic_iterations", 0)
            approved = meta.get("approved", True)
            ragas = meta.get("ragas_score") or {}

            # Meta row
            critic_status = f'<span class="approved">✓ APPROVED first pass</span>' if iterations == 0 else f'<span class="revised">⚠ APPROVED after {iterations} revision(s)</span>'
            st.markdown(f"""
            <div class="meta-row">
                <span>😶 Mood: <b style="color:#e8b84a">{sentiment.get('label','—')} ({sentiment.get('score',0):.0%})</b></span>
                <span>🎨 Tone: <b style="color:#e8b84a">{style.get('tone','—')}</b></span>
                <span>Critic: {critic_status}</span>
            </div>
            """, unsafe_allow_html=True)

            # RAGAS scores
            if ragas:
                c1, c2, c3, c4 = st.columns(4)
                for col, key, label in [
                    (c1, "mood_alignment", "Mood Align"),
                    (c2, "coherence",      "Coherence"),
                    (c3, "engagement",     "Engagement"),
                    (c4, "overall",        "Overall"),
                ]:
                    val = ragas.get(key, 0)
                    col.metric(label, f"{val:.0%}")
                if ragas.get("notes"):
                    st.caption(f"📝 {ragas['notes']}")

            # Story
            story_html = item["story"].replace("\n", "<br>")
            st.markdown(f'<div class="chapter-box">{story_html}</div>', unsafe_allow_html=True)

            # Choices
            if item.get("choices"):
                st.markdown("#### 🔀 What do you do next?")
                cols = st.columns(len(item["choices"]))
                for i, (col, choice) in enumerate(zip(cols, item["choices"])):
                    with col:
                        if st.button(choice, key=f"choice_{item['chapter']}_{i}", use_container_width=True):
                            st.session_state.choice = i
                            st.session_state.profile["mood"] = mood + f" [chose: {choice}]"
                            st.success(f"✓ Selected: {choice}")

else:
    st.markdown("### Your story hasn't begun yet.")
    st.markdown("Fill in your profile in the sidebar and press **✦ Begin My Story**.")

# ── Generate button ──
if st.session_state.profile:
    st.divider()
    next_ch = len(st.session_state.history) + 1
    if st.button(f"📜 Generate Chapter {next_ch}", use_container_width=True):
        with st.spinner(f"⚙ Agents working on Chapter {next_ch} — plot → dialogue → critic loop → compose..."):
            try:
                resp = requests.post(
                    f"{API_URL}/generate_chapter",
                    json=st.session_state.profile,
                    params={"choice": st.session_state.choice},
                    timeout=180,
                )
                data = resp.json()
                st.session_state.history.append(data)
                st.session_state.choice = None
                st.rerun()
            except Exception as e:
                st.error(f"Error: {e}")
                st.info("Make sure the API is running at http://localhost:8000")
