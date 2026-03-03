class QualityMonitor:

    def evaluate_response(self, response):
        if len(response) > 20:
            return "Response quality: Good"
        else:
            return "Response quality: Needs Improvement"