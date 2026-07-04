class Planner:

    def create_plan(self, analysis):

        return {
            "goal": analysis["intent"],
            "steps": [
                "Generate response"
            ]
        }