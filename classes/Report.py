class Report:

    def __init__(self, summary: str, urgency_level: int):
        self.summery = summary
        self.urgency_level = urgency_level
        self.submitted_by = None

    def add_submitted_by(self, agent):
        self.submitted_by = agent
