import boto3

def check_drift():
    client = boto3.client("config")
    res = client.describe_compliance_by_config_rule()
    drifts = []

    for r in res.get("ComplianceByConfigRules", []):
        if r["Compliance"]["ComplianceType"] == "NON_COMPLIANT":
            drifts.append(r["ConfigRuleName"])

    return drifts

def iam_drift_check():
    iam = boto3.client("iam")
    roles = iam.list_roles()
    risky = []

    for role in roles["Roles"]:
        if "Admin" in role["RoleName"]:
            risky.append(role["RoleName"])

    return risky

