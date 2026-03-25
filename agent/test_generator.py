def generate(req):
    test_cases = []

    if "email" in req.lower():
        test_cases.append("Valid email input")
        test_cases.append("Invalid email format")

    if "limit" in req.lower():
        test_cases.append("Check user limit boundary")

    test_cases.append("Empty input")

    return test_cases