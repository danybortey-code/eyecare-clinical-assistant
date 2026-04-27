import re


def extract_number_after_label(text, label_patterns):
    """
    Looks for a number after possible OCT labels.
    Example: Average RNFL Thickness: 77
    """

    for pattern in label_patterns:
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            return float(match.group(1))

    return None


def parse_oct_structured_data(report_text):
    """
    Extracts structured OCT-like values from report text.
    This is still report-based interpretation, not raw image diagnosis.
    """

    text = report_text.lower()

    avg_rnfl = extract_number_after_label(
        report_text,
        [
            r"average rnfl thickness[:\s]+(\d+\.?\d*)",
            r"avg rnfl[:\s]+(\d+\.?\d*)",
            r"rnfl average[:\s]+(\d+\.?\d*)"
        ]
    )

    vertical_cd = extract_number_after_label(
        report_text,
        [
            r"vertical c/d ratio[:\s]+(\d+\.?\d*)",
            r"vertical cup-to-disc ratio[:\s]+(\d+\.?\d*)",
            r"vcd[:\s]+(\d+\.?\d*)"
        ]
    )

    avg_cd = extract_number_after_label(
        report_text,
        [
            r"average c/d ratio[:\s]+(\d+\.?\d*)",
            r"average cup-to-disc ratio[:\s]+(\d+\.?\d*)",
            r"avg c/d[:\s]+(\d+\.?\d*)"
        ]
    )

    quadrants = {
        "superior": "superior" in text,
        "inferior": "inferior" in text,
        "nasal": "nasal" in text,
        "temporal": "temporal" in text
    }

    color_flags = {
        "red": "red" in text,
        "yellow": "yellow" in text,
        "green": "green" in text
    }

    return {
        "average_rnfl": avg_rnfl,
        "vertical_cd_ratio": vertical_cd,
        "average_cd_ratio": avg_cd,
        "quadrant_mentions": quadrants,
        "color_flags": color_flags
    }


def interpret_structured_oct(parsed):
    """
    Converts structured OCT values into clinical-style interpretation.
    """

    notes = []
    risk_points = 0

    avg_rnfl = parsed["average_rnfl"]

    if avg_rnfl is not None:
        if avg_rnfl < 75:
            notes.append(f"Average RNFL thickness is {avg_rnfl} µm, which is below the example normal reference range.")
            risk_points += 2
        elif 75 <= avg_rnfl <= 80:
            notes.append(f"Average RNFL thickness is {avg_rnfl} µm, which is near the lower end of the example normal reference range.")
            risk_points += 1
        else:
            notes.append(f"Average RNFL thickness is {avg_rnfl} µm, which is not clearly low based on the example reference range.")

    if parsed["vertical_cd_ratio"] is not None:
        vcd = parsed["vertical_cd_ratio"]
        if vcd >= 0.7:
            notes.append(f"Vertical C/D ratio is {vcd}, which may be considered enlarged and should be correlated clinically.")
            risk_points += 1
        else:
            notes.append(f"Vertical C/D ratio is {vcd}, which is not strongly flagged by this simple rule.")

    if parsed["average_cd_ratio"] is not None:
        acd = parsed["average_cd_ratio"]
        if acd >= 0.7:
            notes.append(f"Average C/D ratio is {acd}, which may suggest increased glaucoma suspicion depending on disc size.")
            risk_points += 1

    if parsed["quadrant_mentions"]["inferior"] or parsed["quadrant_mentions"]["superior"]:
        notes.append("Superior or inferior quadrant language was detected, which is clinically relevant because glaucomatous RNFL loss often affects these regions.")
        risk_points += 1

    if parsed["color_flags"]["red"]:
        notes.append("Red color coding was detected, which commonly represents outside normal limits on OCT reports.")
        risk_points += 2
    elif parsed["color_flags"]["yellow"]:
        notes.append("Yellow color coding was detected, which commonly represents borderline or suspicious findings.")
        risk_points += 1
    elif parsed["color_flags"]["green"]:
        notes.append("Green color coding was detected, which commonly represents within normal reference limits.")

    if risk_points >= 4:
        structured_status = "Higher Suspicion"
    elif risk_points >= 2:
        structured_status = "Moderate Suspicion"
    elif risk_points == 1:
        structured_status = "Low / Borderline Suspicion"
    else:
        structured_status = "No strong structured OCT concern detected"

    return {
        "structured_status": structured_status,
        "risk_points": risk_points,
        "structured_notes": notes
    }