from app.llm.gemini_client import get_llm_response

def ask_company_info(company_name: str) -> str:
    """
    Basic agent that asks Gemini about a company
    """

    prompt = f"""
    You are a financial assistant.

    Give a short overview of the company {company_name}.
    Include:
    - What the company does
    - Industry
    - Key strengths
    """

    return get_llm_response(prompt)