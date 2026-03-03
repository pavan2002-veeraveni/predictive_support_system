from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()
import logging
import json

logger = logging.getLogger(__name__)

def generate_ai_reasoning(candidate_data, fit_score):

    api_key = os.getenv("OPENROUTER_API_KEY")

    if not api_key:
        return "OpenRouter API key not configured."

    client = OpenAI(
        api_key=api_key,
        base_url="https://openrouter.ai/api/v1"
    )

    prompt = f"""
You are a Senior Talent Intelligence AI.

Return STRICTLY valid JSON.
Do not return text outside JSON.

Structure:

{{
  "executive_snapshot": {{
    "overall_fit": "",
    "technical_strength_level": "",
    "behavioral_readiness": "",
    "risk_level": ""
  }},
  "technical_analysis": {{
    "core_strengths": "",
    "problem_solving_depth": "",
    "complexity_handling": "",
    "learning_curve": ""
  }},
  "behavioral_communication": {{
    "team_collaboration": "",
    "stakeholder_readiness": "",
    "leadership_indicators": "",
    "communication_risk": ""
  }},
  "organizational_fit": {{
    "cultural_alignment": "",
    "performance_environment_suitability": "",
    "growth_potential": ""
  }},
  "risk_matrix": {{
    "short_term_risk": "",
    "long_term_risk": "",
    "mitigation_strategy": ""
  }},
  "interview_focus": {{
    "technical_probing": "",
    "behavioral_probing": "",
    "leadership_probing": ""
  }},
  "final_decision": {{
    "verdict": "",
    "confidence_level": "",
    "justification": ""
  }}
}}

Candidate Data:
Experience: {candidate_data['experience']}
Technical Score: {candidate_data['technical_score']}
Communication Score: {candidate_data['communication_score']}
Skill Match: {candidate_data['skill_match']}
Predicted Fit Score: {fit_score}%
"""

    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.2
    )

    logger.info(
        "llm_reasoning_generated",
        extra={
            "extra_data": {
                "event": "llm_reasoning_generated",
                "model": "openai/gpt-4o-mini"
            }
        }
    )


    raw_output = response.choices[0].message.content

    try:
        structured_output = json.loads(raw_output)
    except Exception:
        structured_output = {"raw_text": raw_output}

    return structured_output