def decide(req):
    decisions = []

    if "payment" in req.lower():
        decisions.append("Add security testing")

    if "limit" in req.lower():
        decisions.append("Add load testing")

    return decisions