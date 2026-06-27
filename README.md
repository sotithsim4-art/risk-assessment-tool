# Cybersecurity Risk Assessment Tool

A Python tool that evaluates a system's cybersecurity risk across five categories and produces a weighted risk score with recommendations.

## Categories Covered
- **Network Security** — Internet exposure, firewalls, traffic monitoring
- **Access Management** — Least privilege, MFA, privileged accounts
- **Data Security** — Sensitive data, encryption, backups
- **Patch Management** — OS updates, patch process, remediation timelines
- **Incident Readiness** — IR plan, training, incident tracking

## How to run

```
python risk_assessment.py
```

## Risk Scoring

Each question is weighted by severity (1–3). Higher-risk answers accumulate points. Final score determines risk level:

- **70%+ = HIGH RISK** — Immediate remediation required
- **40–69% = MODERATE RISK** — Mitigation plan recommended
- **Under 40% = LOW RISK** — Maintain controls and monitor

## Example output

```
=======================================================
  RISK ASSESSMENT REPORT
  Risk Score: 18/38 (47%)
  Risk Level: MODERATE RISK
=======================================================

  NETWORK SECURITY: 5/8 risk [HIGH]
    ⚠ Is the system exposed to the public internet? (weight: 3)

  RECOMMENDATION: Risk mitigation plan recommended.
=======================================================
```

## Why this matters

Risk assessments are a foundational GRC skill. Organizations use them to prioritize security investments, satisfy audit requirements, and protect critical assets. This tool mirrors real-world risk scoring used by SOC and GRC teams.
