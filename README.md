# AISO - AI Security Operations

An MCP-based platform that provisions, scans, and auto-heals cloud infrastructure using Terraform with built-in DevSecOps security.

## Overview

AISO is a comprehensive infrastructure security automation platform that combines:
- **Infrastructure as Code**: Terraform-based provisioning with secure modules
- **Policy Enforcement**: IAM and network policies with automated compliance
- **Security Scanning**: Terraform code scanning and drift detection
- **Auto-Remediation**: Intelligent auto-healing for compliance violations
- **Zero-Trust Architecture**: Bastion host patterns with restricted network access

## Features

### Core Capabilities
- 🏗️ **Secure Infrastructure Modules**: Pre-built, hardened Terraform modules for EC2, VPC, IAM, and Zero-Trust architectures
- 🔒 **Policy Engine**: Enforce security policies automatically during infrastructure creation
- 🔍 **Terraform Scanner**: Detect security issues like world-open access and missing encryption
- 📊 **Drift Detection**: Monitor AWS compliance using Config and identify configuration drift
- 🛠️ **Auto-Remediation**: Automatically fix security violations and compliance issues
- 🚀 **One-Click Deployment**: FastAPI-based API for seamless infrastructure deployment

## Project Structure

```
aiso/
├── mcp_server/              # MCP Server & Command Router
│   ├── main.py             # FastAPI application
│   ├── intent_parser.py    # Natural language intent parsing
│   └── command_router.py   # Command routing & orchestration
├── security/               # Security & Compliance Engine
│   ├── policy_engine.py    # Policy enforcement
│   ├── terraform_scanner.py # Code scanning
│   ├── drift_detector.py   # Drift detection & IAM monitoring
│   └── auto_remediator.py  # Auto-healing logic
├── terraform/              # Infrastructure as Code
│   ├── live/              # Production infrastructure
│   └── modules/           # Reusable secure modules
│       ├── vpc-secure/    # Hardened VPC with IGW & routing
│       ├── ec2-secure/    # IMDSv2 & encrypted instances
│       ├── iam-secure/    # Least privilege IAM roles
│       └── zero-trust/    # Bastion + private subnet pattern
├── policies/              # Security policies
│   ├── iam_policies.json
│   └── network_policies.yaml
└── requirements.txt       # Python dependencies
```

## API Endpoints

### Provisioning
- **POST** `/mcp` - Natural language infrastructure provisioning
  ```json
  {"prompt": "create ec2 instance"}
  ```

- **POST** `/deploy` - Apply Terraform changes
  ```bash
  curl -X POST http://localhost:8000/deploy
  ```

### Security & Compliance
- **GET** `/drift-check` - Detect and auto-remediate configuration drift
- **GET** `/iam-check` - Scan for risky IAM roles (Admin policies)
- **GET** `/zero-trust-status` - Verify Zero-Trust architecture status

## Key Modules

### VPC-Secure
Provisions a hardened VPC with:
- Internet Gateway for public access
- Route tables with controlled traffic patterns

### EC2-Secure
Deploys hardened EC2 instances with:
- IMDSv2 enforcement (metadata protection)
- EBS encryption by default
- IAM instance profiles with least privilege

### IAM-Secure
Creates secure roles with:
- EC2 service assume policy
- CloudWatch Logs permissions only
- Auditability and least privilege

### Zero-Trust
Implements Zero-Trust network design:
- Private subnet for workloads
- Bastion subnet for jump hosts
- Restricted security groups (SSH only from bastion)

## Getting Started

### Prerequisites
- Python 3.8+
- Terraform 1.0+
- AWS CLI configured with credentials
- boto3 for AWS API access

### Installation
```bash
pip install -r requirements.txt
```

### Running the Server
```bash
python -m uvicorn mcp_server.main:app --reload
```

### Deploying Infrastructure
```bash
cd terraform/live
terraform init
terraform apply
```

## Security Features

✅ Encrypted EBS volumes by default  
✅ IMDSv2 enforcement on all EC2 instances  
✅ Least privilege IAM policies  
✅ Zero-Trust network architecture  
✅ Automated compliance scanning  
✅ Configuration drift detection  
✅ Auto-remediation of violations  

## License

GNU General Public License v3 (GPLv3) - See [LICENSE](LICENSE) for details