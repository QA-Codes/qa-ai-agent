def risks(req):
    risk_list = []

    if "limit" in req.lower():
        risk_list.append("Concurrency issue")

    if "email" in req.lower():
        risk_list.append("Validation failure")

    return risk_list