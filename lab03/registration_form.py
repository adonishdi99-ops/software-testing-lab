"""Course registration form with five dropdown fields (task 3.3)."""

DROPDOWNS = {
    "level": ["100", "200", "300", "400"],
    "department": ["Software Eng", "Computer Sci", "Cyber Security"],
    "semester": ["First", "Second"],
    "mode": ["Full-time", "Part-time"],
    "housing": ["Hostel", "Off-campus"],
}


def submit(form):
    """Return "accepted", or the reason the form was rejected."""
    for field, options in DROPDOWNS.items():
        if form.get(field) not in options:
            return f"invalid {field}"
    if form["mode"] == "Part-time" and form["housing"] == "Hostel":
        return "part-time students cannot get a hostel"
    return "accepted"
