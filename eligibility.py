QUALIFICATION_LEVEL = {
    "Any": 0, "10th": 1, "12th": 2, "Diploma": 3,
    "B.Tech": 4, "Degree": 4, "Postgraduate": 5
}

def check_eligibility(user_qualification, user_cgpa, user_percentage, job):
    required = job.get("qualification", "Any")
    if QUALIFICATION_LEVEL.get(user_qualification, 0) < QUALIFICATION_LEVEL.get(required, 0):
        return "May not meet qualification"
    if float(job.get("min_cgpa") or 0) > float(user_cgpa):
        return "May not meet CGPA"
    if float(job.get("min_percentage") or 0) > float(user_percentage):
        return "May not meet 12th percentage"
    return "Meets entered criteria (verify official notification)"
