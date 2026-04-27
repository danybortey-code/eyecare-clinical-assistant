import streamlit as st
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(BASE_DIR, "src")

sys.path.insert(0, SRC_PATH)

from agents.red_flag_agent import detect_red_flags
from agents.oct_agent import interpret_oct_report
from agents.vft_agent import interpret_vft_report
from tools.image_reader import extract_text_from_image
from tools.pdf_reader import extract_text_from_pdf

st.set_page_config(
    page_title="Clinical Eyecare Assistant",
    page_icon="👁️",
    layout="wide"
)

st.markdown("""
<style>
.main {
    background-color: #f7f9fc;
}
.hero {
    padding: 25px;
    border-radius: 18px;
    background: linear-gradient(90deg, #0f172a, #1e3a8a);
    color: white;
    margin-bottom: 20px;
}
.card {
    padding: 20px;
    border-radius: 16px;
    background-color: white;
    box-shadow: 0 4px 14px rgba(0,0,0,0.08);
    margin-bottom: 15px;
}
.metric-card {
    padding: 18px;
    border-radius: 16px;
    background-color: white;
    border-left: 6px solid #2563eb;
    box-shadow: 0 4px 14px rgba(0,0,0,0.08);
}
.warning-card {
    padding: 18px;
    border-radius: 16px;
    background-color: #fff7ed;
    border-left: 6px solid #f97316;
}
.danger-card {
    padding: 18px;
    border-radius: 16px;
    background-color: #fef2f2;
    border-left: 6px solid #dc2626;
}
.success-card {
    padding: 18px;
    border-radius: 16px;
    background-color: #f0fdf4;
    border-left: 6px solid #16a34a;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>👁️ Clinical Eyecare Assistant</h1>
    <p>Symptom triage, OCT/VFT interpretation, red-flag detection, and patient education in one clinical workflow.</p>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.header("Clinical Settings")
    mode = st.radio("Select Mode", ["Patient Mode", "Doctor Mode"])
    st.markdown("---")
    st.write("**System Modules**")
    st.write("✅ Red Flag Agent")
    st.write("✅ OCT Interpreter")
    st.write("✅ VFT Interpreter")
    st.write("✅ OCR Upload")
    st.write("✅ Structured OCT Parser")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🩺 Intake",
    "📤 Results",
    "📊 Dashboard",
    "📘 Education",
    "📄 Summary"
])

# -------------------------
# TAB 1: INTAKE
# -------------------------
with tab1:
    st.subheader("Patient Symptom Intake")

    col1, col2 = st.columns([2, 1])

    with col1:
        symptoms = st.text_area(
            "Describe symptoms",
            placeholder="Example: sudden blurry vision, flashes, floaters, eye pain...",
            height=150
        )

    with col2:
        duration = st.selectbox(
            "Duration",
            ["Less than 24 hours", "1-3 days", "1 week", "Several weeks", "Months"]
        )

        pain_level = st.slider("Pain level", 0, 10, 0)

        vision_affected = st.radio(
            "Is vision affected?",
            ["No", "Yes", "Not sure"]
        )

    if st.button("Run Symptom Triage"):
        if symptoms.strip():
            triage_result = detect_red_flags(symptoms)

            st.session_state["symptoms"] = symptoms
            st.session_state["duration"] = duration
            st.session_state["pain_level"] = pain_level
            st.session_state["vision_affected"] = vision_affected
            st.session_state["triage_result"] = triage_result

            if triage_result["red_flags"]:
                st.markdown('<div class="danger-card">', unsafe_allow_html=True)
                st.subheader("⚠️ Red Flags Detected")
                st.write(f"**Urgency Level:** {triage_result['urgency']}")
                for flag in triage_result["red_flags"]:
                    st.write(f"- {flag['message']}")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="success-card">', unsafe_allow_html=True)
                st.subheader("No Major Red Flags Detected")
                st.write(f"**Urgency Level:** {triage_result['urgency']}")
                st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.warning("Please enter symptoms before running triage.")

# -------------------------
# TAB 2: RESULTS UPLOAD
# -------------------------
with tab2:
    st.subheader("Upload OCT or Visual Field Test Results")

    uploaded_file = st.file_uploader(
        "Upload result image or PDF",
        type=["jpg", "jpeg", "png", "pdf"]
    )

    report_type = st.selectbox(
        "Result type",
        ["OCT Report", "Visual Field Test (VFT) Report"]
    )

    if uploaded_file is not None:
        file_type = uploaded_file.type

        if "image" in file_type:
            extracted_text = extract_text_from_image(uploaded_file)
        elif "pdf" in file_type:
            extracted_text = extract_text_from_pdf(uploaded_file)
        else:
            extracted_text = ""

        st.session_state["extracted_text"] = extracted_text
        st.session_state["report_type"] = report_type

        with st.expander("View extracted text"):
            st.write(extracted_text if extracted_text else "No text extracted.")

        if st.button("Interpret Uploaded Result"):
            if extracted_text:
                if report_type == "OCT Report":
                    result = interpret_oct_report(extracted_text, mode)
                    st.session_state["oct_result"] = result

                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.subheader("OCT Interpretation")
                    st.write(result["summary"])
                    st.write(f"**OCT Status:** {result['oct_status']['oct_status']}")
                    st.write(result["oct_status"]["status_explanation"])

                    st.subheader("Structured OCT Analysis")
                    st.write(f"**Structured status:** {result['structured_interpretation']['structured_status']}")
                    st.write(f"**Risk points:** {result['structured_interpretation']['risk_points']}")

                    for note in result["structured_interpretation"]["structured_notes"]:
                        st.write(f"- {note}")

                    st.markdown('</div>', unsafe_allow_html=True)

                else:
                    result = interpret_vft_report(extracted_text, mode)
                    st.session_state["vft_result"] = result

                    st.markdown('<div class="card">', unsafe_allow_html=True)
                    st.subheader("VFT Interpretation")
                    st.write(result["summary"])
                    st.write(f"**VFT Status:** {result['vft_status']['vft_status']}")
                    st.write(result["vft_status"]["status_explanation"])

                    if result["vft_findings"]:
                        st.subheader("Detected VFT Findings")
                        for item in result["vft_findings"]:
                            st.write(f"**Finding:** {item['finding']}")
                            st.write(f"**Explanation:** {item['explanation']}")

                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.warning("No readable text found in the uploaded file.")

# -------------------------
# TAB 3: DASHBOARD
# -------------------------
with tab3:
    st.subheader("Clinical Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    triage = st.session_state.get("triage_result")
    oct_result = st.session_state.get("oct_result")
    vft_result = st.session_state.get("vft_result")

    with col1:
        urgency = triage["urgency"] if triage else "Not assessed"
        st.markdown(f"""
        <div class="metric-card">
            <h4>🩺 Triage</h4>
            <h3>{urgency}</h3>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        oct_status = oct_result["structured_interpretation"]["structured_status"] if oct_result else "Not uploaded"
        st.markdown(f"""
        <div class="metric-card">
            <h4>🧠 OCT Risk</h4>
            <h3>{oct_status}</h3>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        vft_status = vft_result["vft_status"]["vft_status"] if vft_result else "Not uploaded"
        st.markdown(f"""
        <div class="metric-card">
            <h4>📈 VFT Status</h4>
            <h3>{vft_status}</h3>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        red_flags = len(triage["red_flags"]) if triage else 0
        st.markdown(f"""
        <div class="metric-card">
            <h4>⚠️ Red Flags</h4>
            <h3>{red_flags}</h3>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    st.subheader("Combined Clinical Reasoning")

    if oct_result and vft_result:
        oct_risk = oct_result["structured_interpretation"]["risk_points"]
        vft_abnormal = "Abnormal" in vft_result["vft_status"]["vft_status"]

        if oct_risk >= 3 and vft_abnormal:
            st.markdown('<div class="danger-card">', unsafe_allow_html=True)
            st.write("**Combined concern is elevated.** OCT structural findings and VFT functional findings both suggest possible clinically significant change.")
            st.write("This should be reviewed with an optometrist or ophthalmologist.")
            st.markdown('</div>', unsafe_allow_html=True)
        elif oct_risk >= 2 or vft_abnormal:
            st.markdown('<div class="warning-card">', unsafe_allow_html=True)
            st.write("**Moderate concern.** One result suggests possible abnormality. Clinical correlation is recommended.")
            st.markdown('</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div class="success-card">', unsafe_allow_html=True)
            st.write("No strong combined OCT/VFT concern detected from the uploaded reports.")
            st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.info("Upload both OCT and VFT reports to activate combined reasoning.")

# -------------------------
# TAB 4: EDUCATION
# -------------------------
with tab4:
    st.subheader("Eye Health Education Center")

    topic = st.selectbox(
        "Choose a topic",
        ["Glaucoma", "Cataract", "Age-related Macular Degeneration", "Dry Eye", "Red Flags"]
    )

    education = {
        "Glaucoma": "Glaucoma is a group of eye conditions that can damage the optic nerve. OCT and visual field testing are commonly used to monitor structural and functional changes.",
        "Cataract": "A cataract is clouding of the natural lens of the eye. It can cause blurry vision, glare, and difficulty seeing at night.",
        "Age-related Macular Degeneration": "AMD affects the macula, the central part of the retina. OCT can help detect changes such as drusen or fluid.",
        "Dry Eye": "Dry eye occurs when tears are insufficient or unstable. Symptoms include burning, foreign body sensation, redness, and fluctuating vision.",
        "Red Flags": "Sudden vision loss, flashes, floaters, severe pain, trauma, chemical exposure, and curtain-like vision changes should be assessed urgently."
    }

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write(education[topic])
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------------
# TAB 5: SUMMARY
# -------------------------
with tab5:
    st.subheader("Patient Summary")

    symptoms = st.session_state.get("symptoms", "No symptoms entered.")
    triage = st.session_state.get("triage_result")
    oct_result = st.session_state.get("oct_result")
    vft_result = st.session_state.get("vft_result")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.write("**Symptoms:**")
    st.write(symptoms)

    if triage:
        st.write("**Triage:**")
        st.write(triage["urgency"])

    if oct_result:
        st.write("**OCT Summary:**")
        st.write(oct_result["structured_interpretation"]["structured_status"])

    if vft_result:
        st.write("**VFT Summary:**")
        st.write(vft_result["vft_status"]["vft_status"])

    st.write("**Disclaimer:**")
    st.write("This tool provides educational decision support only and does not replace a comprehensive eye examination.")

    st.markdown('</div>', unsafe_allow_html=True)