import pathlib
import requests
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="J.A.R.V.I.S. // Mark LXXXV Spatial HUD",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(
    """
    <style>
      #MainMenu, footer, header { visibility: hidden; height: 0; }
      .block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100vw !important;
      }
      iframe {
        border: none !important;
        width: 100vw !important;
        height: 100vh !important;
        display: block !important;
      }
      [data-testid="stSidebar"] {
        background: rgba(2, 14, 28, 0.96);
        border-right: 1px solid rgba(0, 229, 255, 0.35);
      }
    </style>
    """,
    unsafe_allow_html=True,
)

BASE_DIR = pathlib.Path(__file__).parent
HUD_FILE = BASE_DIR / "index.html"


def check_bridge_health(url: str) -> tuple[bool, str]:
    try:
        r = requests.get(f"{url.rstrip('/')}/health", timeout=2.5)
        if r.ok:
            data = r.json()
            model = data.get("model", "ready")
            ollama_ok = data.get("ollama_reachable", False)
            return True, f"Online · Model: {model} · Ollama: {'OK' if ollama_ok else 'Offline'}"
        return False, f"HTTP {r.status_code}"
    except Exception as exc:
        return False, f"Unreachable ({exc.__class__.__name__})"


with st.sidebar:
    st.markdown("### ⚙ J.A.R.V.I.S. HUD Host")
    bridge_url = st.text_input("PC Bridge URL", value="http://127.0.0.1:8765")
    if st.button("Test Bridge Link", use_container_width=True):
        ok, msg = check_bridge_health(bridge_url)
        if ok:
            st.success(msg)
        else:
            st.warning(msg)

    st.divider()
    st.markdown("**Quick HUD Upload**")
    uploaded = st.file_uploader("Replace index.html (optional)", type=["html"])
    if uploaded is not None:
        HUD_FILE.write_bytes(uploaded.getvalue())
        st.success("Updated index.html — refresh to load.")

    st.caption("Tip: Collapse this sidebar for full-screen AR/HUD view.")


if not HUD_FILE.exists():
    st.error("`index.html` not found next to `app.py`.")
    st.info("Save the merged J.A.R.V.I.S. HTML file as `index.html` in this folder, or upload it in the sidebar.")
    st.stop()

hud_html = HUD_FILE.read_text(encoding="utf-8")

hud_html = hud_html.replace(
    'value="http://127.0.0.1:8765"',
    f'value="{bridge_url}"',
)

components.html(hud_html, height=900, scrolling=False)
