
from modules.ai_review import review_code

def optimize_code(code, language):
    prompt_code = f"""
    Optimize this {language} code.

    Provide:
    1. Improved code
    2. Performance improvements
    3. Readability improvements
    4. Explanation of changes

    Code:
    {code}
    """

    return review_code(prompt_code, language)
