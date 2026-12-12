
import streamlit as st
from PIL import Image
from pathlib import Path
from datetime import datetime

from chatbot.assistant import analyze_shrimp_image
import textwrap


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Aqua Mitra | Aquaculture Intelligence",
    page_icon="🐟",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ==========================================
# STORAGE
# ==========================================

IMAGE_DIR = Path("captured_data/images")
AUDIO_DIR = Path("captured_data/audio")

IMAGE_DIR.mkdir(parents=True, exist_ok=True)
AUDIO_DIR.mkdir(parents=True, exist_ok=True)


# ==========================================
# CUSTOM UI THEME
# ==========================================

st.markdown("""
<style>

/* Main application */
.stApp {
    background-color: #F3F8F8;
    color: #173442;
    font-family: 'Segoe UI', sans-serif;
}

/* Main content width */
.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* Hide default Streamlit footer */
footer {
    visibility: hidden;
}

/* Hero section */
.hero {
    background: linear-gradient(120deg, #102B3B, #155467);
    padding: 34px;
    border-radius: 20px;
    margin-bottom: 28px;
    color: white;
}

.hero-brand {
    color: #8BE0D0;
    font-size: 15px;
    font-weight: 700;
    letter-spacing: 3px;
}

.hero-title {
    color: white;
    font-size: 38px;
    font-weight: 750;
    margin: 12px 0 8px 0;
}

.hero-description {
    color: #D1E5E8;
    font-size: 15px;
    margin-bottom: 18px;
}

.hero-tag {
    display: inline-block;
    background: rgba(139, 224, 208, 0.13);
    color: #A8F0DF;
    border: 1px solid rgba(139, 224, 208, 0.3);
    padding: 6px 12px;
    border-radius: 20px;
    font-size: 12px;
    margin-right: 7px;
}

/* Section headings */
.section-heading {
    color: #173B49;
    font-size: 21px;
    font-weight: 700;
    margin-bottom: 5px;
}

.section-description {
    color: #6B8188;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Cards */
div[data-testid="stVerticalBlockBorderWrapper"] {
    background: #FFFFFF;
    border: 1px solid #DCE9E8;
    border-radius: 16px;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(100deg, #138F83, #1CA99A);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 12px 18px;
    font-weight: 700;
    min-height: 48px;
    transition: 0.2s ease;
}

.stButton > button:hover {
    background: #10786F;
    color: white;
    border: none;
}

/* Text areas */
.stTextArea textarea {
    background-color: #FAFCFC;
    color: #173442;
    border: 1px solid #D5E4E3;
    border-radius: 10px;
}

/* Input labels */
label {
    color: #294C58 !important;
    font-weight: 600 !important;
}

/* Divider */
hr {
    border-color: #DCE9E8;
}

/* Assessment panel */
.assessment-header {
    background: #102B3B;
    padding: 20px 24px;
    border-radius: 14px 14px 0 0;
    color: white;
}

.assessment-header h3 {
    color: #FFFFFF;
    margin: 0;
    font-size: 22px;
}

.assessment-header p {
    color: #B9D5D8;
    margin: 6px 0 0 0;
    font-size: 13px;
}

/* Footer */
.footer {
    text-align: center;
    color: #789096;
    font-size: 12px;
    padding: 25px 0 5px 0;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HERO / BRANDING
# ==========================================


# ==========================================
# HERO / BRANDING
# ==========================================

st.html("""
<div class="hero">

    <div class="hero-brand">
        🐟 AQUA MITRA
    </div>

    <div class="hero-title">
        Aquaculture Intelligence
    </div>

    <div class="hero-description">
        Your intelligent companion for aquatic animal
        health, disease screening and smart aquaculture
        management.
    </div>

    <div>
        <span class="hero-tag">✦ AI IMAGE ANALYSIS</span>
        <span class="hero-tag">🎙 VOICE INPUT</span>
        <span class="hero-tag">💬 SMART ASSISTANT</span>
    </div>

</div>
""")

# ==========================================
# INPUT WORKSPACE
# ==========================================

st.markdown(
    '<div class="section-heading">Your Health Assessment Workspace</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="section-description">'
    'Provide an image and describe what you have observed.'
    '</div>',
    unsafe_allow_html=True
)

camera_image = None
image = None
voice_recording = None

left_column, right_column = st.columns(
    [1.15, 0.85],
    gap="large"
)


# ==========================================
# IMAGE CAPTURE CARD
# ==========================================

with left_column:

    with st.container(border=True):

        st.markdown("### 📷 Image Capture")

        st.caption(
            "Capture a clear image of the shrimp for visual assessment."
        )

        camera_image = st.camera_input(
            "Open camera and capture shrimp",
            key="shrimp_camera"
        )

        if camera_image:

            image = Image.open(camera_image).convert("RGB")

            st.image(
                image,
                caption="Captured shrimp image",
                width=450
            )

            st.success("Image ready for analysis.")

        else:

            st.info(
                "Your captured image will appear here."
            )


# ==========================================
# VOICE INPUT CARD
# ==========================================

with right_column:

    with st.container(border=True):

        st.markdown("### 🎙️ Voice Assistant")

        st.caption(
            "Record your observations or describe unusual pond behaviour."
        )

        st.info(
            "Example: My shrimp have stopped eating "
            "and are swimming near the surface."
        )

        voice_recording = st.audio_input(
            "Record your observation",
            key="farmer_voice"
        )

        if voice_recording:

            st.audio(voice_recording)

            st.success(
                "Voice recording captured."
            )

        else:

            st.caption(
                "No voice recording yet."
            )


# ==========================================
# TEXT INPUT
# ==========================================

st.write("")

with st.container(border=True):

    st.markdown("### 💬 Ask Aqua Mitra")

    st.caption(
        "Describe symptoms, ask questions or provide additional context."
    )

    text_query = st.text_area(
        "Your question or observation",
        placeholder=(
            "Example: Some shrimp have white spots "
            "and are swimming near the surface. "
            "What could be the possible reasons?"
        ),
        height=110,
        key="farmer_question"
    )


# ==========================================
# ANALYSIS BUTTON
# ==========================================

st.write("")

_, button_column, _ = st.columns([1, 2, 1])

with button_column:

    analyze_button = st.button(
        "🧠  Analyze with Aqua Mitra",
        type="primary",
        use_container_width=True
    )


if analyze_button:

    if not camera_image and not voice_recording and not text_query.strip():

        st.warning(
            "Please provide an image, voice recording "
            "or written question before continuing."
        )

    elif not camera_image:

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        if voice_recording:

            audio_path = AUDIO_DIR / f"voice_{timestamp}.wav"

            audio_path.write_bytes(
                voice_recording.getvalue()
            )

            st.success("Voice recording saved.")

        if text_query.strip():

            st.info(
                "Your written observation is available, "
                "but image-based AI assessment requires "
                "a captured shrimp image."
            )

        else:

            st.warning(
                "Image capture is required for the current "
                "AI visual assessment."
            )

    else:

        timestamp = datetime.now().strftime(
            "%Y%m%d_%H%M%S_%f"
        )

        # Save image
        image_path = IMAGE_DIR / f"shrimp_{timestamp}.jpg"

        image.save(image_path)

        # Save audio
        if voice_recording:

            audio_path = AUDIO_DIR / f"voice_{timestamp}.wav"

            audio_path.write_bytes(
                voice_recording.getvalue()
            )

        

# ==================================
# AI ASSESSMENT
# ==================================

st.write("")


st.html("""
<div class="assessment-header">
    <h3>🧠 Aqua Mitra AI Assessment</h3>
    <p>
        Multimodal intelligence · Preliminary visual assessment
    </p>
</div>
""")




try:

    with st.spinner(
        "Aqua Mitra is examining your shrimp image..."
    ):

        assessment = analyze_shrimp_image(
            image=image,
            question=text_query
        )

    # Display AI results
    with st.container(border=True):

        st.success(
            "AI assessment generated successfully!"
        )

        st.markdown(assessment)

        st.divider()

        st.markdown("#### Important Note")

        st.info(
            "This is a preliminary AI-assisted assessment. "
            "Visual image analysis alone cannot confirm a disease. "
            "Laboratory testing and expert evaluation may be "
            "necessary for an accurate diagnosis."
        )

except Exception as e:

    st.error(
        "Unable to complete AI analysis. Please try again."
    )

    with st.expander("Technical error details"):
        st.code(str(e))

        

# ==========================================
# FOOTER
# ==========================================

st.divider()


st.html("""
<div class="footer">
    <strong>AQUA MITRA</strong><br>
    Intelligent Aquaculture Health and Monitoring Platform<br><br>
    Smarter Insights. Healthier Aquaculture.
</div>
""")
