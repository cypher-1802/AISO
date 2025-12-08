def auto_heal(drifts):
    actions = []

    for d in drifts:
        if "security" in d.lower():
            actions.append("Restrict SG rules")
        if "encryption" in d.lower():
            actions.append("Enable encryption")

    return actions
