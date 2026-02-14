from notifications.pushover_client import PushoverClient
from notifications.sendgrid_client import SendGridClient

ESCALATION_KEYWORDS = [
    "salary", "compensation", "pay", "rate",
    "visa", "sponsorship", "relocation", "relocate",
    "interview", "availability", "schedule",
    "start date", "notice period",
    "contract", "freelance",
    "phone", "email", "contact", "meeting", "call"
]

class EscalationAgent:
    def __init__(self, confidence_threshold: float = 0.65):
        self.confidence_threshold = confidence_threshold
        self.pushover = PushoverClient()
        self.sendgrid = SendGridClient()

    def should_escalate(self, question: str, confidence: float) -> bool:
        q = question.lower()

        if confidence < self.confidence_threshold:
            return True

        for kw in ESCALATION_KEYWORDS:
            if kw in q:
                return True

        return False

    def notify(self, question: str, answer: str, confidence: float):
        title = "Resume Bot Escalation"

        push_message = (
            f"Recruiter Question:\n{question}\n\n"
            f"Confidence: {confidence:.2f}\n\n"
            f"Draft Answer:\n{answer[:800]}"
        )

        email_subject = "Resume Bot Escalation Alert"
        email_content = (
            f"Recruiter Question:\n{question}\n\n"
            f"Confidence: {confidence:.2f}\n\n"
            f"Draft Answer:\n{answer}\n"
        )

        self.pushover.send(title=title, message=push_message, priority=1)
        self.sendgrid.send_email(subject=email_subject, content=email_content)
