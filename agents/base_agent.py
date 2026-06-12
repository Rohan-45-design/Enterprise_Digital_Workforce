class BaseAgent:

    def __init__(self, name, skills):
        self.name = name
        self.skills = skills

    def get_name(self):
        return self.name

    def get_skills(self):
        return self.skills