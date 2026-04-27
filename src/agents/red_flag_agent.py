def detect_red_flags(symptoms_text):
    """
    Detects serious eye symptoms that may need urgent care.
    This is rule-based for safety and transparency.
    """

    text = symptoms_text.lower()

    red_flags = {
        "sudden vision loss": "Emergency: sudden vision loss may need same-day medical attention.",
        "flashes": "Urgent: flashes may be linked to retinal problems.",
        "floaters": "Urgent: new floaters may need retinal evaluation.",
        "severe eye pain": "Emergency: severe eye pain can be serious.",
        "eye pain": "Urgent: eye pain should be assessed by an eye doctor.",
        "light sensitivity": "Urgent: light sensitivity with pain/redness can be concerning.",
        "trauma": "Emergency: eye injury or trauma should be assessed immediately.",
        "chemical": "Emergency: chemical exposure requires immediate flushing and urgent care.",
        "curtain": "Emergency: a curtain/shadow over vision can suggest retinal detachment.",
        "halos": "Urgent: halos around lights with pain may be concerning.",
        "double vision": "Urgent: new double vision should be evaluated."
    }

    detected = []

    for keyword, message in red_flags.items():
        if keyword in text:
            detected.append({
                "keyword": keyword,
                "message": message
            })

    if detected:
        urgency = "Emergency/Urgent"
    else:
        urgency = "Routine/Education"

    return {
        "urgency": urgency,
        "red_flags": detected
    }