def calculate_roi(agents: list) -> dict:
    """
    Simple ROI calculation engine
    """

    HOURS_PER_TASK = 2          # assume 1 task = 2 hours
    COST_PER_HOUR = 500         # ₹500 per hour (example)

    total_agents = len(agents)
    hours_saved = total_agents * HOURS_PER_TASK
    cost_saved = hours_saved * COST_PER_HOUR

    return {
        "total_agents": total_agents,
        "hours_saved": hours_saved,
        "cost_saved": cost_saved
    }
