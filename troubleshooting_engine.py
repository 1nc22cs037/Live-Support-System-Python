class TroubleshootingEngine:

    def analyze_issue(self, user_input):
        user_input = user_input.lower()

        if "internet" in user_input:
            return "Please restart your router and check cable connections."
        elif "slow" in user_input:
            return "Try clearing cache and restarting the application."
        elif "error" in user_input:
            return "Please reinstall the software and try again."
        else:
            return "I will forward this issue to a human support agent."