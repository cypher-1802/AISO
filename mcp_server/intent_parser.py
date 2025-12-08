def parse_intent(text: str):
    text = text.lower()

    if "create" in text and "ec2" in text:
        return {"action": "CREATE_EC2"}

    if "scan" in text:
        return {"action": "SCAN_TERRAFORM"}

    if "drift" in text:
        return {"action": "CHECK_DRIFT"}

    return {"action": "UNKNOWN"}
