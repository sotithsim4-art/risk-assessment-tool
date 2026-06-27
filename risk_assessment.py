import datetime

questions = [
    {
        "category": "NETWORK SECURITY",
        "items": [
            ("Is the system exposed to the public internet?", 3, True),
            ("Are firewall rules documented and reviewed regularly?", 2, False),
            ("Is network traffic monitored for anomalies?", 2, False),
            ("Are unused ports and services disabled?", 1, False),
        ]
    },
    {
        "category": "ACCESS MANAGEMENT",
        "items": [
            ("Do users have more access than their role requires?", 3, True),
            ("Is multi-factor authentication (MFA) enforced?", 3, False),
            ("Are privileged accounts limited and monitored?", 2, False),
            ("Are access rights reviewed when employees leave?", 2, False),
        ]
    },
    {
        "category": "DATA SECURITY",
        "items": [
            ("Does the system store sensitive or regulated data?", 3, True),
            ("Is data encrypted at rest and in transit?", 3, False),
            ("Are data retention and disposal policies in place?", 1, False),
            ("Are backups tested and stored securely?", 2, False),
        ]
    },
    {
        "category": "PATCH MANAGEMENT",
        "items": [
            ("Are operating systems and software regularly updated?", 2, False),
            ("Is there a formal patch management process?", 2, False),
            ("Are critical patches applied within 30 days?", 2, False),
        ]
    },
    {
        "category": "INCIDENT READINESS",
        "items": [
            ("Is there a documented incident response plan?", 2, False),
            ("Has the incident response plan been tested in the last year?", 2, False),
            ("Are staff trained to recognize and report security incidents?", 2, False),
            ("Is there a process for logging and tracking incidents?", 1, False),
        ]
    },
]

def run_assessment():
    total_risk = 0
    max_risk = 0
    category_results = []

    print("=" * 55)
    print("  CYBERSECURITY RISK ASSESSMENT TOOL")
    print("  Answer Y (Yes) or N (No) for each question")
    print("=" * 55)

    for section in questions:
        category = section["category"]
        items = section["items"]
        cat_risk = 0
        cat_max = 0
        cat_flags = []

        print(f"\n--- {category} ---")

        for question, weight, risk_if_yes in items:
            while True:
                answer = input(f"  {question}\n  > ").strip().upper()
                if answer in ["Y", "N"]:
                    break
                print("  Please enter Y or N.")

            cat_max += weight
            if (answer == "Y" and risk_if_yes) or (answer == "N" and not risk_if_yes):
                cat_risk += weight
                cat_flags.append((question, weight))

        total_risk += cat_risk
        max_risk += cat_max
        category_results.append({
            "category": category,
            "risk": cat_risk,
            "max": cat_max,
            "flags": cat_flags
        })

    return category_results, total_risk, max_risk

def print_report(category_results, total_risk, max_risk):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    risk_pct = round((total_risk / max_risk) * 100)

    if risk_pct >= 70:
        level = "HIGH RISK"
        action = "Immediate remediation required."
    elif risk_pct >= 40:
        level = "MODERATE RISK"
        action = "Risk mitigation plan recommended."
    else:
        level = "LOW RISK"
        action = "Maintain controls and monitor regularly."

    print("\n" + "=" * 55)
    print("  RISK ASSESSMENT REPORT")
    print(f"  Date:       {now}")
    print(f"  Risk Score: {total_risk}/{max_risk} ({risk_pct}%)")
    print(f"  Risk Level: {level}")
    print("=" * 55)

    for result in category_results:
        cat_pct = round((result["risk"] / result["max"]) * 100) if result["max"] > 0 else 0
        status = "HIGH" if cat_pct >= 70 else "MODERATE" if cat_pct >= 40 else "LOW"
        print(f"\n  {result['category']}: {result['risk']}/{result['max']} risk [{status}]")
        for flag, weight in result["flags"]:
            print(f"    ⚠ {flag} (weight: {weight})")

    print("\n" + "=" * 55)
    print(f"  RECOMMENDATION: {action}")
    print("=" * 55)

    save = input("\nSave report to file? (Y/N): ").strip().upper()
    if save == "Y":
        filename = f"risk_report_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        with open(filename, "w") as f:
            f.write(f"RISK ASSESSMENT REPORT\n")
            f.write(f"Date: {now}\n")
            f.write(f"Risk Score: {total_risk}/{max_risk} ({risk_pct}%)\n")
            f.write(f"Risk Level: {level}\n\n")
            for result in category_results:
                f.write(f"\n{result['category']}: {result['risk']}/{result['max']} risk\n")
                for flag, weight in result["flags"]:
                    f.write(f"  FLAG: {flag} (weight: {weight})\n")
            f.write(f"\nRECOMMENDATION: {action}\n")
        print(f"Report saved to {filename}")

category_results, total_risk, max_risk = run_assessment()
print_report(category_results, total_risk, max_risk)
