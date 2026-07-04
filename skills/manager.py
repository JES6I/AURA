from skills.app import AppSkill


class SkillManager:

    def __init__(self):
        self.apps = AppSkill()

    def execute(self, action, parameters):

        if action == "open_app":
            return self.apps.open(parameters["app"])

        return None