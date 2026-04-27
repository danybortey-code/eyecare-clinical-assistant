def generate_clinical_reasoning(triage_result=None, oct_result=None, vft_result=None):
    """
    Combines symptoms, OCT, and VFT outputs into one clinical-style reasoning summary.
    This is decision support only, not diagnosis.
    """

    reasoning = []
    next_steps = []
    concern_score = 0

    # Symptom / red flag contribution
    if triage_result:
        red_flags = triage_result.get("red_flags", [])

        if red_flags:
            concern_score += 3
            reasoning.append("Red-flag symptoms were detected, which increases urgency.")
            next_steps.append("Seek same-day or urgent eye care, especially if symptoms are sudden or worsening.")
        else:
            reasoning.append("No major red-flag symptoms were detected from the symptom intake.")

    # OCT contribution
    if oct_result:
        oct_structured = oct_result.get("structured_interpretation", {})
        oct_status = oct_structured.get("structured_status", "Not assessed")
        oct_points = oct_structured.get("risk_points", 0)

        concern_score += oct_points

        if oct_points >= 4:
            reasoning.append("OCT structured findings suggest higher suspicion based on RNFL/C/D/color or quadrant signals.")
            next_steps.append("Review OCT findings with an optometrist or ophthalmologist and correlate with optic nerve exam.")
        elif oct_points >= 2:
            reasoning.append("OCT structured findings suggest moderate concern and should be clinically correlated.")
            next_steps.append("Consider follow-up OCT, optic nerve evaluation, and comparison with prior scans.")
        elif oct_points == 1:
            reasoning.append("OCT findings show mild or borderline signals.")
            next_steps.append("Monitor over time and compare with future scans.")
        else:
            reasoning.append("No strong OCT concern was detected by the structured parser.")

    # VFT contribution
    if vft_result:
        vft_status = vft_result.get("vft_status", {}).get("vft_status", "")

        if "Abnormal" in vft_status:
            concern_score += 3
            reasoning.append("Visual field testing suggests an abnormal functional finding.")
            next_steps.append("Repeat or confirm visual field testing if needed and correlate with OCT/optic nerve findings.")
        elif "Borderline" in vft_status:
            concern_score += 2
            reasoning.append("Visual field testing suggests borderline or reliability-related concern.")
            next_steps.append("Consider repeat visual field testing to confirm reliability and pattern.")
        elif "Within Normal Limits" in vft_status:
            reasoning.append("Visual field text suggests findings within normal limits.")

    # Final concern level
    if concern_score >= 7:
        final_level = "High Concern"
        action = "Urgent clinical review recommended."
        confidence = "Moderate to High"
    elif concern_score >= 4:
        final_level = "Moderate Concern"
        action = "Clinical follow-up recommended."
        confidence = "Moderate"
    elif concern_score >= 1:
        final_level = "Low / Borderline Concern"
        action = "Monitor and review with an eye care provider if symptoms persist."
        confidence = "Low to Moderate"
    else:
        final_level = "Low Concern"
        action = "No strong concern detected from available inputs."
        confidence = "Low"

    if not next_steps:
        next_steps.append(action)

    return {
        "concern_score": concern_score,
        "final_level": final_level,
        "confidence": confidence,
        "reasoning": reasoning,
        "next_steps": next_steps,
        "action": action
    }