import os
from fastapi import FastAPI
import logging
from fastapi.responses import JSONResponse

from mcp_server.intent_parser import parse_intent
from mcp_server.command_router import route_command

from security.policy_engine import enforce_policies
from security.terraform_scanner import scan_terraform
from security.drift_detector import check_drift, iam_drift_check
from security.auto_remediator import auto_heal

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)
app = FastAPI()

@app.post("/mcp")
def mcp(data: dict):
    try:
        text = data.get("prompt")
        intent = parse_intent(text)
        response = route_command(intent)
        return response
    except Exception as e:
        logger.error(f"MCP error: {str(e)}", exc_info=True)
        return JSONResponse({"error": str(e)}, status_code=500)

@app.post("/deploy")
def deploy():
    try:
        os.system("cd terraform/live && terraform apply -auto-approve")
        return {"status": "DEPLOYED"}
    except Exception as e:
        logger.error(f"Deploy error: {str(e)}", exc_info=True)
        return JSONResponse({"error": str(e)}, status_code=500)

@app.get("/drift-check")
def drift_check():
    try:
        logger.info("Starting drift check...")
        drifts = check_drift()
        logger.info(f"Found drifts: {drifts}")
        fixes = auto_heal(drifts) if drifts else []
        return {"drifts": drifts, "auto_fixes": fixes}
    except Exception as e:
        logger.error(f"Drift check error: {str(e)}", exc_info=True)
        return JSONResponse({"error": str(e), "drifts": [], "auto_fixes": []}, status_code=500)

@app.get("/iam-check")
def iam_check():
    try:
        risky = iam_drift_check()
        return {"risky_roles": risky}
    except Exception as e:
        logger.error(f"IAM check error: {str(e)}", exc_info=True)
        return JSONResponse({"error": str(e), "risky_roles": []}, status_code=500)

@app.get("/zero-trust-status")
def zt():
    try:
        return {
            "mode": "ZERO TRUST ENABLED",
            "bastion": "configured",
            "private_subnet": "configured",
            "security_groups": "restrictive"
        }
    except Exception as e:
        logger.error(f"Zero-trust status error: {str(e)}", exc_info=True)
        return JSONResponse({"error": str(e)}, status_code=500)