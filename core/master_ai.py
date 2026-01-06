from core.industry_engine import generate_profiles
from core.agent_creator import create_agent
from core.work_engine import perform_work
from core.roi_engine import calculate_roi

def build_industry_agents(industry: str):
    profiles = generate_profiles(industry)

    agents = []
    for profile in profiles:
        agent = create_agent(profile, industry)
        agent = perform_work(agent)
        agents.append(agent)

    roi = calculate_roi(agents)

    return {
        "industry": industry,
        "roi_summary": roi,
        "agents": agents
    }
