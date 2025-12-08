def scan_terraform(tf):
    issues = []

    if "0.0.0.0/0" in tf:
        issues.append("World open access")

    if "encrypted = true" not in tf:
        issues.append("Missing encryption")

    return issues
