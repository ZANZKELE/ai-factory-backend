from core.tool_registry import TOOLS

def create_agent(profile_name: str, industry: str) -> dict:
    profile_lower = profile_name.lower()

    agent = {
        "agent_name": f"{profile_name.replace(' ', '_')}_AI",
        "industry": industry,
        "role": profile_name,
        "tools": [],
        "permissions": ["read", "analyze"],
        "status": "created"
    }

    if "seo" in profile_lower or "marketing" in profile_lower:
        agent["tools"] = TOOLS["marketing"]
    elif "analyst" in profile_lower:
        agent["tools"] = TOOLS["analytics"]
    elif "hr" in profile_lower:
        agent["tools"] = TOOLS["hr"]
    elif "finance" in profile_lower:
        agent["tools"] = TOOLS["finance"]

    return agent
