from security.policy_engine import enforce_policies
from security.terraform_scanner import scan_terraform
from security.drift_detector import check_drift
from security.auto_remediator import auto_heal

def route_command(intent: dict):
    action = intent.get("action")

    if action == "CREATE_EC2":
        tf_code = enforce_policies("ec2")
        return {"terraform": tf_code}

    if action == "SCAN_TERRAFORM":
        return {"issues": scan_terraform("dummy")}

    if action == "CHECK_DRIFT":
        drifts = check_drift()
        return {"drifts": drifts, "fixes": auto_heal(drifts)}

    return {"error": "Unknown command"}
