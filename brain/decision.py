class DecisionEngine:

    def choose(self, analysis, plan):

        if analysis["requires_skill"]:
            return "skill"

        return "llm"