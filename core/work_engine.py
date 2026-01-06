def perform_work(agent: dict) -> dict:
    role = agent["role"].lower()

    if "seo" in role:
        work = "Generated SEO audit report with keyword suggestions"
    elif "marketing" in role:
        work = "Created digital marketing campaign plan"
    elif "analyst" in role:
        work = "Generated analytics and performance insights"
    elif "hr" in role:
        work = "Prepared hiring and onboarding checklist"
    elif "finance" in role:
        work = "Generated financial cost and risk analysis"
    else:
        work = "General operational task completed"

    agent["work_done"] = work
    agent["status"] = "completed"

    return agent
