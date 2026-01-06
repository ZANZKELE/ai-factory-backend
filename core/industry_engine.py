import os
from typing import List
import openai

openai.api_key = os.getenv("OPENAI_API_KEY")

def generate_profiles(industry: str) -> List[str]:
    """
    SAFE AI MODE:
    - AI try karega
    - Fail hua to fallback profiles return karega
    """

    prompt = f"""
    List 4 common job profiles in the {industry} industry.
    Return ONLY a comma-separated list.
    Example:
    SEO Specialist, Marketing Analyst
    """

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            timeout=10
        )

        text = response.choices[0].message["content"]

        profiles = [p.strip() for p in text.split(",") if p.strip()]

        # safety check
        if len(profiles) == 0:
            raise ValueError("Empty AI response")

        return profiles

    except Exception as e:
        print("⚠ AI failed, using fallback:", e)

        # 🔒 FALLBACK (NO CRASH)
        if "marketing" in industry.lower():
            return [
                "SEO Specialist",
                "Content Strategist",
                "Marketing Analyst"
            ]

        if "finance" in industry.lower():
            return [
                "Financial Analyst",
                "Accountant"
            ]

        return ["General Operations Analyst"]
