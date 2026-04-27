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

st.set_page_config(page_title="Eyecare Clinical Assistant", layout="wide")

st.title("👁️ Clinical Eyecare Assistant")

mode = st.sidebar.selectbox(
    "Select Mode",
    ["Patient Mode", "Doctor Mode"]
)

tab1, tab2, tab3, tab4 = st.tabs([
    "Symptom Checker",
    "Upload Results",
    "Education",
    "Summary"
])

with tab1:
    st.header("Describe your symptoms")

    user_input = st.text_area("Enter symptoms")

    if st.button("Analyze Symptoms"):
        if user_input.strip():
            result = detect_red_flags(user_input)

            st.subheader("Triage Result")
            st.write(f"Urgency Level: {result['urgency']}")

            if result["red_flags"]:
                st.subheader("⚠️ Detected Red Flags")
                for flag in result["red_flags"]:
                    st.write(f"- {flag['message']}")
            else:
                st.write("No major red flags detected.")
        else:
            st.warning("Please enter symptoms before analyzing.")

with tab2:
    st.header("Upload Eye Test Results")

    uploaded_file = st.file_uploader(
        "Upload OCT / VFT / Report (JPG, PNG, PDF)",
        type=["jpg", "jpeg", "png", "pdf"]
    )

    report_type = st.selectbox(
        "What type of result are you uploading?",
        ["OCT Report", "Visual Field Test (VFT) Report"]
    )

    extracted_text = ""

    if uploaded_file is not None:
        file_type = uploaded_file.type

        if "image" in file_type:
            extracted_text = extract_text_from_image(uploaded_file)

        elif "pdf" in file_type:
            extracted_text = extract_text_from_pdf(uploaded_file)

        st.subheader("Extracted Text")
        st.write(extracted_text if extracted_text else "No text extracted.")

        if st.button("Interpret Results"):
            if extracted_text:
                if report_type == "OCT Report":
                    oct_result = interpret_oct_report(extracted_text, mode)

                    st.subheader("OCT Interpretation")
                    st.write(oct_result["summary"])

                    st.subheader("OCT Status")
                    st.write(f"**Status:** {oct_result['oct_status']['oct_status']}")
                    st.write(oct_result["oct_status"]["status_explanation"])

                    if oct_result["oct_status"]["detected_terms"]:
                        st.write("**Detected status terms:**")
                        for term in oct_result["oct_status"]["detected_terms"]:
                            st.write(f"- {term}")

                    st.subheader("Structured OCT Analysis")
                    st.write(f"**Structured status:** {oct_result['structured_interpretation']['structured_status']}")
                    st.write(f"**Risk points:** {oct_result['structured_interpretation']['risk_points']}")

                    if oct_result["structured_interpretation"]["structured_notes"]:
                        for note in oct_result["structured_interpretation"]["structured_notes"]:
                            st.write(f"- {note}")

                    st.subheader("Detected OCT Findings")
                    if oct_result["oct_findings"]:
                        for item in oct_result["oct_findings"]:
                            st.write(f"**Finding:** {item['finding']}")
                            st.write(f"**Explanation:** {item['explanation']}")
                    else:
                        st.write("No OCT-specific findings detected.")

                else:
                    vft_result = interpret_vft_report(extracted_text, mode)

                    st.subheader("VFT Interpretation")
                    st.write(vft_result["summary"])

                    st.subheader("VFT Status")
                    st.write(f"**Status:** {vft_result['vft_status']['vft_status']}")
                    st.write(vft_result["vft_status"]["status_explanation"])

                    if vft_result["vft_status"]["detected_terms"]:
                        st.write("**Detected status terms:**")
                        for term in vft_result["vft_status"]["detected_terms"]:
                            st.write(f"- {term}")

                    st.subheader("Detected VFT Findings")
                    if vft_result["vft_findings"]:
                        for item in vft_result["vft_findings"]:
                            st.write(f"**Finding:** {item['finding']}")
                            st.write(f"**Explanation:** {item['explanation']}")
                    else:
                        st.write("No VFT-specific findings detected.")
            else:
                st.warning("No readable text found in the uploaded file.")

with tab3:
    st.header("Learn About Eye Conditions")
    topic = st.selectbox("Choose topic", ["Glaucoma", "Cataract", "AMD", "Dry Eye"])

with tab4:
    st.header("Patient Summary")
    st.write("Summary will appear here")