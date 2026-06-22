from services.llm_service import LLMService


class ImpactAgent:

    def __init__(self):

        self.llm = LLMService()

    def analyze(self, differences):

        system_prompt = """
        You are a banking policy analyst.

        Analyze the differences between
        two versions of a policy.

        Explain:

        1. Change
        2. Business Impact
        3. Compliance Impact
        4. Risk Level

        Return in structured format.
        """

        return self.llm.generate_response(
            system_prompt,
            differences
        )