import os
import streamlit as st

st.set_page_config(page_title="AI Filmmaking Toolkit", page_icon="🎬", layout="wide")

st.title("🎬 AI Filmmaking Toolkit")
st.caption("An experimental open-source assistant for screenwriting, scene breakdowns, and cinematography planning.")

with st.sidebar:
    st.header("Settings")
    api_key = st.text_input(
        "Anthropic API key",
        type="password",
        value=os.getenv("ANTHROPIC_API_KEY", ""),
        help="Your key is used only for the request you make. Do not commit it to GitHub."
    )
    model = st.selectbox(
        "Claude model",
        ["claude-sonnet-4-5", "claude-haiku-4-5"],
        index=0
    )
    st.caption("You need your own Anthropic API access and API key to generate results.")

mode = st.radio(
    "Choose a tool",
    ["Scene Breakdown", "Shot List Generator", "Screenplay Feedback"],
    horizontal=True
)

if mode == "Scene Breakdown":
    st.subheader("Scene Breakdown")
    scene = st.text_area(
        "Paste a scene or describe what happens",
        height=220,
        placeholder="INT. OLD HOUSE - NIGHT\nA woman enters a dark room..."
    )
    instruction = "Break this scene into: scene objective, beats, characters, props, location and time, emotional shifts, continuity risks, and production considerations. Be concise and practical."
elif mode == "Shot List Generator":
    st.subheader("Cinematography Shot List")
    scene = st.text_area(
        "Describe the scene",
        height=180,
        placeholder="A character waits alone at a railway station during heavy rain..."
    )
    col1, col2 = st.columns(2)
    with col1:
        visual_style = st.selectbox(
            "Visual approach",
            ["Naturalistic", "Cinematic / dramatic", "Documentary", "Vintage / nostalgic", "Music video"]
        )
        aspect = st.selectbox("Aspect ratio", ["2.39:1", "16:9", "9:16", "4:3"])
    with col2:
        coverage = st.selectbox("Coverage level", ["Lean (5–8 shots)", "Standard (9–14 shots)", "Detailed (15–20 shots)"])
        camera = st.text_input("Camera / lens notes (optional)", placeholder="Sony FX3, 35mm / 50mm primes")
    instruction = (
        f"Create a practical cinematography shot list for this scene. Visual approach: {visual_style}. "
        f"Aspect ratio: {aspect}. Coverage: {coverage}. Camera notes: {camera or 'Not specified'}. "
        "Return a table with shot number, shot size, angle/movement, lens suggestion, composition, "
        "lighting idea, action, and sound/continuity notes. Keep choices motivated by story; do not "
        "assume expensive equipment or locations."
    )
else:
    st.subheader("Screenplay Feedback")
    scene = st.text_area(
        "Paste your screenplay scene",
        height=260,
        placeholder="Paste screenplay text here..."
    )
    instruction = (
        "Give constructive screenplay feedback covering clarity, character intention, subtext, pacing, "
        "dialogue, visual storytelling, and scene structure. Identify strengths first, then specific "
        "revision suggestions. Do not rewrite the whole scene unless asked."
    )

if st.button("Generate with Claude", type="primary", disabled=not scene.strip()):
    if not api_key:
        st.error("Add your Anthropic API key in the sidebar first.")
    else:
        try:
            from anthropic import Anthropic
            client = Anthropic(api_key=api_key)
            with st.spinner("Working on your filmmaking breakdown..."):
                response = client.messages.create(
                    model=model,
                    max_tokens=2500,
                    system=(
                        "You are an experienced film development and cinematography assistant. "
                        "Give practical, production-aware advice. Clearly label assumptions and avoid "
                        "presenting creative suggestions as facts."
                    ),
                    messages=[{
                        "role": "user",
                        "content": f"{instruction}\n\nSource scene:\n{scene}"
                    }]
                )
            answer = "\n\n".join(
                block.text for block in response.content if getattr(block, "type", None) == "text"
            )
            st.markdown("### Result")
            st.markdown(answer)
            st.download_button(
                "Download result as Markdown",
                data=answer,
                file_name="filmmaking-notes.md",
                mime="text/markdown"
            )
        except ImportError:
            st.error("The Anthropic package is missing. Run: pip install -r requirements.txt")
        except Exception as exc:
            st.error(f"Request failed: {exc}")

st.divider()
st.caption("Open-source starter project. Review generated creative decisions before using them in production.")
