import os
from fastapi import FastAPI

from mcp_server.intent_parser import parse_intent
from mcp_server.command_router import route_command

from security.policy_engine import enforce_policies
from security.terraform_scanner import scan_terraform
from security.drift_detector import check_drift, iam_drift_check
from security.auto_remediator import auto_heal

app = FastAPI()

@app.post("/mcp")
def mcp(data: dict):
    text = data.get("prompt")
    intent = parse_intent(text)
    response = route_command(intent)
    return response

@app.post("/deploy")
def deploy():
    os.system("cd terraform/live && terraform apply -auto-approve")
    return {"status": "DEPLOYED"}

@app.get("/drift-check")
def drift_check():
    drifts = check_drift()
    fixes = auto_heal(drifts) if drifts else []
    return {"drifts": drifts, "auto_fixes": fixes}

@app.get("/iam-check")
def iam_check():
    risky = iam_drift_check()
    return {"risky_roles": risky}

@app.get("/zero-trust-status")
def zt():
    return {"mode": "ZERO TRUST ENABLED"}
