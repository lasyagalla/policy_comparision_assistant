from services.llm_service import LLMService


class ImpactAgent:

    def __init__(self):

        self.llm = LLMService()

    def analyze(
            self,
            differences
    ):

        system_prompt = """
        You are a compliance analyst.

        Analyze policy changes.

        Explain:

        1. What changed
        2. Business impact
        3. Compliance impact
        4. Risk impact

        Return structured output.
        """

        return self.llm.generate_response(
            system_prompt,
            differences
        )