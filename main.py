from conversation_engine import ConversationEngine
from troubleshooting_engine import TroubleshootingEngine
from quality_monitor import QualityMonitor
from report_generator import ReportGenerator


def main():
    conversation = ConversationEngine()
    troubleshooting = TroubleshootingEngine()
    quality = QualityMonitor()
    report = ReportGenerator()

    conversation.greet_user()
    user_input = conversation.get_user_input()

    response = troubleshooting.analyze_issue(user_input)
    print("Support:", response)

    quality_result = quality.evaluate_response(response)
    print(quality_result)

    report.generate_report(user_input, response)


if __name__ == "__main__":
    main()