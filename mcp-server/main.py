from fastapi import FastAPI
from security.policy_engine import enforce_policies
from security.terraform_scanner import scan_terraform

app = FastAPI()

@app.post("/mcp")
async def handle_request(request: dict):
    user_text = request.get("prompt")

    terraform_code = enforce_policies(user_text)
    issues = scan_terraform(terraform_code)

    if issues:
        return {"status": "BLOCKED", "issues": issues}
    
    return {
        "status": "READY",
        "terraform": terraform_code
    }