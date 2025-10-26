class MissionControl:
    @staticmethod
    def analyzer_report(report):
        if report.urgency_level >= 4:
            return "Immediate response required."
        if report.urgency_level == 3:
            return "High priority. Monitor closely."
        else:
            return "Routine analysis."