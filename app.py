import streamlit as st
import sys
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_PATH = os.path.join(BASE_DIR, "src")
sys.path.insert(0, SRC_PATH)

from agents.red_flag_agent import detect_red_flags
from agents.oct_agent import interpret_oct_report
from agents.vft_agent import interpret_vft_report
from agents.llm_explanation_agent import generate_llm_explanation
from agents.llm_classifier_agent import classify_with_llm

from tools.image_reader import extract_text_from_image
from tools.pdf_reader import extract_text_from_pdf
from tools.clinical_reasoning import generate_clinical_reasoning

st.set_page_config(
    page_title="Clinical Eyecare Assistant",
    page_icon="👁️",
    layout="wide"
)

st.markdown("""
<style>
.block-container { padding-top: 2rem; }
.hero {
    padding: 30px;
    border-radius: 22px;
    background: linear-gradient(135deg, #0f172a, #1d4ed8);
    color: white;
    margin-bottom: 25px;
}
.card {
    background: white;
    padding: 22px;
    border-radius: 18px;
    box-shadow: 0px 4px 16px rgba(0,0,0,0.08);
    margin-bottom: 18px;
}
.red-card {
    background: #fef2f2;
    border-left: 7px solid #dc2626;
    padding: 20px;
    border-radius: 16px;
}
.orange-card {
    background: #fff7ed;
    border-left: 7px solid #f97316;
    padding: 20px;
    border-radius: 16px;
}
.green-card {
    background: #f0fdf4;
    border-left: 7px solid #16a34a;
    padding: 20px;
    border-radius: 16px;
}
.blue-card {
    background: #eff6ff;
    border-left: 7px solid #2563eb;
    padding: 20px;
    border-radius: 16px;
}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("👁️ Eyecare App")
    mode = st.radio("Mode", ["Patient Mode", "Doctor Mode"])

    page = st.radio(
        "Navigation",
        [
            "🏠 Home",
            "🩺 Patient Intake",
            "📤 Results Interpreter",
            "📊 Clinical Dashboard",
            "📘 Education Center",
            "📄 Summary"
        ]
    )

    st.markdown("---")
    st.caption("Decision-support only. Not a diagnosis.")

if page == "🏠 Home":
    st.markdown("""
    <div class="hero">
        <h1>Clinical Eyecare Assistant</h1>
        <p>A multi-agent eyecare decision-support app for symptom triage, OCT/VFT interpretation, LLM classification, and clinical reasoning.</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="card">
        <h3>🩺 Patient Intake</h3>
        <p>Structured symptom collection with red-flag detection.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="card">
        <h3>📤 Results Interpreter</h3>
        <p>Upload OCT or VFT reports as images or PDFs for interpretation.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="card">
        <h3>🤖 Local LLM Layer</h3>
        <p>Uses Ollama/Llama 3.2 for clinical classification and explanation.</p>
        </div>
        """, unsafe_allow_html=True)

elif page == "🩺 Patient Intake":
    st.header("🩺 Structured Patient Intake")

    col1, col2 = st.columns([2, 1])

    with col1:
        symptoms = st.text_area(
            "Describe symptoms",
            placeholder="Example: sudden blurry vision, flashes, floaters, eye pain...",
            height=160
        )

    with col2:
        duration = st.selectbox(
            "Duration",
            ["Less than 24 hours", "1–3 days", "1 week", "Several weeks", "Months"]
        )
        pain_level = st.slider("Pain level", 0, 10, 0)
        vision_affected = st.radio("Is vision affected?", ["No", "Yes", "Not sure"])

    if st.button("Run Clinical Intake"):
        if symptoms.strip():
            triage_result = detect_red_flags(symptoms)

            st.session_state["symptoms"] = symptoms
            st.session_state["duration"] = duration
            st.session_state["pain_level"] = pain_level
            st.session_state["vision_affected"] = vision_affected
            st.session_state["triage_result"] = triage_result

            if triage_result["red_flags"]:
                st.markdown('<div class="red-card">', unsafe_allow_html=True)
                st.subheader("⚠️ Red Flags Detected")
                st.write(f"**Urgency:** {triage_result['urgency']}")
                for flag in triage_result["red_flags"]:
                    st.write(f"- {flag['message']}")
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="green-card">', unsafe_allow_html=True)
                st.subheader("No Major Red Flags Detected")
                st.write(f"**Urgency:** {triage_result['urgency']}")
                st.markdown('</div>', unsafe_allow_html=True)

            st.markdown("---")
            if st.button("Run LLM Symptom Classification"):
                with st.spinner("Classifying symptoms with local Ollama LLM..."):
                    llm_classification = classify_with_llm(
                        symptoms,
                        task="symptom triage",
                        mode=mode
                    )
                st.subheader("LLM Symptom Classification")
                st.write(llm_classification)
        else:
            st.warning("Please enter symptoms first.")

elif page == "📤 Results Interpreter":
    st.header("📤 OCT / VFT Results Interpreter")

    uploaded_file = st.file_uploader(
        "Upload OCT or VFT report",
        type=["jpg", "jpeg", "png", "pdf"]
    )

    report_type = st.selectbox(
        "Report type",
        ["OCT Report", "Visual Field Test (VFT) Report"]
    )

    if uploaded_file is not None:
        if "image" in uploaded_file.type:
            extracted_text = extract_text_from_image(uploaded_file)
        elif "pdf" in uploaded_file.type:
            extracted_text = extract_text_from_pdf(uploaded_file)
        else:
            extracted_text = ""

        st.session_state["extracted_text"] = extracted_text

        with st.expander("View extracted text"):
            st.write(extracted_text if extracted_text else "No readable text extracted.")

        if st.button("Interpret Result"):
            if not extracted_text:
                st.warning("No readable text found.")
            elif report_type == "OCT Report":
                oct_result = interpret_oct_report(extracted_text, mode)
                st.session_state["oct_result"] = oct_result

                st.markdown('<div class="blue-card">', unsafe_allow_html=True)
                st.subheader("OCT Interpretation")
                st.write(oct_result["summary"])
                st.write(f"**OCT Status:** {oct_result['oct_status']['oct_status']}")
                st.write(f"**Structured Status:** {oct_result['structured_interpretation']['structured_status']}")
                st.write(f"**Risk Points:** {oct_result['structured_interpretation']['risk_points']}")

                for note in oct_result["structured_interpretation"]["structured_notes"]:
                    st.write(f"- {note}")

                st.markdown('</div>', unsafe_allow_html=True)

            else:
                vft_result = interpret_vft_report(extracted_text, mode)
                st.session_state["vft_result"] = vft_result

                st.markdown('<div class="blue-card">', unsafe_allow_html=True)
                st.subheader("VFT Interpretation")
                st.write(vft_result["summary"])
                st.write(f"**VFT Status:** {vft_result['vft_status']['vft_status']}")
                st.write(vft_result["vft_status"]["status_explanation"])

                for item in vft_result["vft_findings"]:
                    st.write(f"**Finding:** {item['finding']}")
                    st.write(f"**Explanation:** {item['explanation']}")

                st.markdown('</div>', unsafe_allow_html=True)

        if extracted_text and st.button("Run LLM Report Classification"):
            task = "OCT report interpretation" if report_type == "OCT Report" else "visual field test interpretation"
            with st.spinner("Classifying uploaded report with local Ollama LLM..."):
                llm_report_classification = classify_with_llm(
                    extracted_text,
                    task=task,
                    mode=mode
                )
            st.subheader("LLM Report Classification")
            st.write(llm_report_classification)

elif page == "📊 Clinical Dashboard":
    st.header("📊 Clinical Dashboard")

    triage_result = st.session_state.get("triage_result")
    oct_result = st.session_state.get("oct_result")
    vft_result = st.session_state.get("vft_result")

    reasoning = generate_clinical_reasoning(
        triage_result=triage_result,
        oct_result=oct_result,
        vft_result=vft_result
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("Final Concern", reasoning["final_level"])

    with c2:
        st.metric("Concern Score", reasoning["concern_score"])

    with c3:
        st.metric("Confidence", reasoning["confidence"])

    with c4:
        red_flags = len(triage_result["red_flags"]) if triage_result else 0
        st.metric("Red Flags", red_flags)

    st.markdown("---")

    if reasoning["final_level"] == "High Concern":
        card_class = "red-card"
    elif reasoning["final_level"] == "Moderate Concern":
        card_class = "orange-card"
    else:
        card_class = "green-card"

    st.markdown(f'<div class="{card_class}">', unsafe_allow_html=True)

    st.subheader("Clinical Reasoning")
    for item in reasoning["reasoning"]:
        st.write(f"- {item}")

    st.subheader("Recommended Next Steps")
    for step in reasoning["next_steps"]:
        st.write(f"- {step}")

    st.write(f"**Action:** {reasoning['action']}")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("---")
    st.subheader("Local LLM Clinical Layer")

    clinical_summary = f"""
Final concern level: {reasoning['final_level']}
Concern score: {reasoning['concern_score']}
Confidence: {reasoning['confidence']}
Reasoning: {reasoning['reasoning']}
Next steps: {reasoning['next_steps']}
Action: {reasoning['action']}
"""

    col_a, col_b = st.columns(2)

    with col_a:
        if st.button("Generate LLM Explanation"):
            with st.spinner("Generating explanation with local Ollama model..."):
                llm_explanation = generate_llm_explanation(clinical_summary, mode)
            st.subheader("LLM Explanation")
            st.write(llm_explanation)

    with col_b:
        if st.button("Generate LLM Clinical Classification"):
            with st.spinner("Classifying clinical summary with local Ollama model..."):
                llm_classification = classify_with_llm(
                    clinical_summary,
                    task="integrated clinical dashboard classification",
                    mode=mode
                )
            st.subheader("LLM Clinical Classification")
            st.write(llm_classification)

elif page == "📘 Education Center":
    st.header("📘 Eye Health Education Center")

    topic = st.selectbox(
        "Choose a topic",
        ["Glaucoma", "Cataract", "AMD", "Dry Eye", "Red Flags"]
    )

    education = {
        "Glaucoma": "Glaucoma is a group of eye conditions that can damage the optic nerve. OCT and visual field testing help monitor structural and functional changes.",
        "Cataract": "A cataract is clouding of the natural lens, often causing blurred vision, glare, and difficulty seeing at night.",
        "AMD": "Age-related macular degeneration affects the macula and can cause central vision problems. OCT can show drusen, fluid, or retinal changes.",
        "Dry Eye": "Dry eye occurs when the tear film is unstable or insufficient. Symptoms include burning, irritation, redness, and fluctuating vision.",
        "Red Flags": "Sudden vision loss, flashes, floaters, severe eye pain, trauma, chemical exposure, and curtain-like vision changes need urgent attention."
    }

    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write(education[topic])
    st.markdown('</div>', unsafe_allow_html=True)

elif page == "📄 Summary":
    st.header("📄 Patient Summary")

    symptoms = st.session_state.get("symptoms", "No symptoms entered.")
    triage_result = st.session_state.get("triage_result")
    oct_result = st.session_state.get("oct_result")
    vft_result = st.session_state.get("vft_result")

    st.markdown('<div class="card">', unsafe_allow_html=True)

    st.subheader("Symptoms")
    st.write(symptoms)

    if triage_result:
        st.subheader("Triage")
        st.write(triage_result["urgency"])

    if oct_result:
        st.subheader("OCT Summary")
        st.write(oct_result["structured_interpretation"]["structured_status"])

    if vft_result:
        st.subheader("VFT Summary")
        st.write(vft_result["vft_status"]["vft_status"])

    st.subheader("Disclaimer")
    st.write("This tool provides educational clinical decision support only and does not replace a comprehensive eye examination.")

    st.markdown('</div>', unsafe_allow_html=True)