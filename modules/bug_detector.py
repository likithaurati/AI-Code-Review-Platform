
from modules.ai_review import review_code

def detect_bugs(code, language):
    prompt_code = f"""
    Analyze the following {language} code
    specifically for bugs and security issues.

    Identify:
    1. Syntax errors
    2. Logical errors
    3. Runtime errors
    4. Security issues
    5. Severity of each issue

    Code:
    {code}
    """

    return review_code(prompt_code, language)
