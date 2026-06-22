from services.llm_service import LLMService


class SummarizationAgent:

    def __init__(self):

        self.llm = LLMService()

    def summarize(
            self,
            document_text
    ):

        system_prompt = """
        You are a banking policy analyst.

        Create a concise summary of the document.

        Include:

        1. Purpose
        2. Important policies
        3. Timelines
        4. Compliance obligations
        """

        return self.llm.generate_response(
            system_prompt,
            document_text
        )
    
    def answer_question(self,legacy_text,modern_text,question):

        system_prompt = """
            You are a Banking Compliance Analyst.

            Answer questions using both the
            Legacy and Modern documents.

            If the topic exists in both documents:

            1. Explain the topic.
            2. Explain how it worked in Legacy.
            3. Explain how it works in Modern.
            4. Explain the impact of the change.

            Return structured answers.
            """

        user_prompt = f"""
        LEGACY DOCUMENT:

        {legacy_text[:5000]}

        MODERN DOCUMENT:

        {modern_text[:5000]}

        QUESTION:

        {question}
        """

        return self.llm.generate_response(
            system_prompt,
            user_prompt
        )