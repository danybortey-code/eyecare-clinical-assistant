def detect_vft_status(report_text):
    """
    Detects whether visual field test language suggests normal,
    borderline, or abnormal findings.
    """

    text = report_text.lower()

    abnormal_terms = [
        "outside normal limits",
        "abnormal",
        "arcuate defect",
        "nasal step",
        "field loss",
        "visual field loss",
        "superior defect",
        "inferior defect",
        "central scotoma",
        "paracentral scotoma",
        "hemianopia",
        "generalized depression",
        "glaucoma hemifield test outside normal limits"
    ]

    borderline_terms = [
        "borderline",
        "suspicious",
        "possible defect",
        "possible progression",
        "low reliability",
        "fixation losses",
        "false positives",
        "false negatives"
    ]

    normal_terms = [
        "within normal limits",
        "normal visual field",
        "full field",
        "no significant defect",
        "glaucoma hemifield test within normal limits"
    ]

    for term in abnormal_terms:
        if term in text:
            return {
                "vft_status": "Abnormal / Outside Normal Limits",
                "detected_terms": [term],
                "status_explanation": "The visual field report text suggests an abnormal field finding. This should be reviewed with an eye doctor and correlated with optic nerve/OCT findings."
            }

    for term in borderline_terms:
        if term in text:
            return {
                "vft_status": "Borderline / Suspicious",
                "detected_terms": [term],
                "status_explanation": "The visual field report text suggests borderline, suspicious, or reliability-related findings. Repeat testing or clinical correlation may be needed."
            }

    for term in normal_terms:
        if term in text:
            return {
                "vft_status": "Within Normal Limits",
                "detected_terms": [term],
                "status_explanation": "The visual field report text suggests no major visual field defect was detected."
            }

    return {
        "vft_status": "Unable to Determine",
        "detected_terms": [],
        "status_explanation": "The uploaded text does not contain enough visual field status language to determine whether the field is normal, borderline, or abnormal."
    }


def interpret_vft_report(report_text, mode="Patient Mode"):
    """
    Interprets common visual field test terms.
    """

    text = report_text.lower()
    findings = []

    vft_status = detect_vft_status(report_text)

    vft_terms = {
        "arcuate defect": {
            "patient": "An arcuate defect means there is a curved area of reduced vision. This pattern can sometimes be seen in glaucoma.",
            "doctor": "Arcuate defect detected. Correlate with RNFL/GCC thinning and optic nerve appearance."
        },
        "nasal step": {
            "patient": "A nasal step means part of the side vision near the nose shows a step-like change. This can be relevant in glaucoma testing.",
            "doctor": "Nasal step detected. Consider glaucomatous field loss pattern and correlate structurally."
        },
        "central scotoma": {
            "patient": "A central scotoma means there may be a reduced spot near the center of vision.",
            "doctor": "Central scotoma detected. Consider macular, optic nerve, or neurologic causes depending on context."
        },
        "generalized depression": {
            "patient": "Generalized depression means the overall field sensitivity appears reduced. This may happen for many reasons, including cataract or poor test reliability.",
            "doctor": "Generalized depression detected. Consider media opacity, cataract, poor reliability, or diffuse retinal/optic nerve disease."
        },
        "low reliability": {
            "patient": "Low reliability means the test results may not be fully dependable and may need to be repeated.",
            "doctor": "Low reliability detected. Review fixation losses, false positives, false negatives, and repeat if needed."
        }
    }

    for term, explanations in vft_terms.items():
        if term in text:
            findings.append({
                "finding": term,
                "explanation": explanations["doctor"] if mode == "Doctor Mode" else explanations["patient"]
            })

    return {
        "vft_status": vft_status,
        "vft_findings": findings,
        "summary": "Visual field report reviewed for status language and common clinical findings."
    }