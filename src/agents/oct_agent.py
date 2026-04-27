from tools.oct_structured_parser import parse_oct_structured_data, interpret_structured_oct


def detect_oct_status(report_text):
    text = report_text.lower()

    abnormal_terms = [
        "outside normal limits", "abnormal", "rnfl thinning", "gcc thinning",
        "significant thinning", "superior thinning", "inferior thinning",
        "temporal thinning", "nasal thinning", "red sector", "below normal",
        "reduced rnfl"
    ]

    borderline_terms = [
        "borderline", "borderline thinning", "possible thinning",
        "suspicious", "yellow sector", "watch", "monitor"
    ]

    normal_terms = [
        "within normal limits", "normal rnfl", "normal gcc",
        "no thinning", "healthy rnfl", "green sector"
    ]

    for term in abnormal_terms:
        if term in text:
            return {
                "oct_status": "Abnormal / Outside Normal Limits",
                "detected_terms": [term],
                "status_explanation": "The OCT report text suggests findings that may be outside the normal range. This should be reviewed with an eye doctor."
            }

    for term in borderline_terms:
        if term in text:
            return {
                "oct_status": "Borderline / Suspicious",
                "detected_terms": [term],
                "status_explanation": "The OCT report text suggests borderline or suspicious findings. This may need monitoring or correlation with eye pressure, optic nerve appearance, and visual field testing."
            }

    for term in normal_terms:
        if term in text:
            return {
                "oct_status": "Within Normal Limits",
                "detected_terms": [term],
                "status_explanation": "The OCT report text suggests findings within normal limits based on the words detected."
            }

    return {
        "oct_status": "Unable to Determine",
        "detected_terms": [],
        "status_explanation": "The uploaded text does not contain enough OCT status language to determine whether findings are normal, borderline, or abnormal."
    }


def interpret_oct_report(report_text, mode="Patient Mode"):
    text = report_text.lower()
    findings = []

    oct_status = detect_oct_status(report_text)

    structured_data = parse_oct_structured_data(report_text)
    structured_interpretation = interpret_structured_oct(structured_data)

    oct_terms = {
        "rnfl thinning": {
            "patient": "RNFL thinning means the nerve fiber layer appears thinner than expected. This can sometimes be seen in glaucoma risk.",
            "doctor": "RNFL thinning detected. Consider correlation with IOP, optic nerve appearance, C/D ratio, and visual field defects."
        },
        "gcc thinning": {
            "patient": "GCC thinning means some inner retinal layers may be thinner than expected, which can be relevant in glaucoma assessment.",
            "doctor": "GCC thinning detected. Correlate with RNFL profile, macular scan quality, and glaucoma suspicion."
        },
        "macular edema": {
            "patient": "Macular edema means swelling near the central retina. This can affect central vision and should be reviewed by an eye doctor.",
            "doctor": "Macular edema detected. Consider diabetic macular edema, vein occlusion, inflammation, or other retinal pathology."
        },
        "drusen": {
            "patient": "Drusen are small deposits under the retina. They can be associated with age-related macular degeneration.",
            "doctor": "Drusen detected. Consider AMD staging and monitor for CNV or geographic atrophy risk."
        },
        "retinal thinning": {
            "patient": "Retinal thinning means part of the retina looks thinner than expected. The meaning depends on location and other findings.",
            "doctor": "Retinal thinning detected. Correlate with OCT layer segmentation, history, and functional testing."
        }
    }

    for term, explanations in oct_terms.items():
        if term in text:
            findings.append({
                "finding": term,
                "explanation": explanations["doctor"] if mode == "Doctor Mode" else explanations["patient"]
            })

    return {
        "oct_status": oct_status,
        "structured_data": structured_data,
        "structured_interpretation": structured_interpretation,
        "oct_findings": findings,
        "summary": "OCT report reviewed for status language, structured values, and common clinical findings."
    }