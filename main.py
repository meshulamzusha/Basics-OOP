from classes.Agent import Agent
from classes.IntelTools import IntelTools
from classes.MissionControl import MissionControl
from classes.Report import Report

if __name__ == '__main__':
    agent = Agent('kodkode', 5)
    report = Report("summery for somthing", 4)
    report.add_submitted_by(agent)
    transmission = MissionControl.analyzer_report(report)
    IntelTools.log_transmission(report.submitted_by.code_name, transmission)