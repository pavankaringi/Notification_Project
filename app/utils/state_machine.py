class AlertState:
    def handle(self, alert):
        raise NotImplementedError

class UnreadState(AlertState):
    def handle(self, alert):
        alert.status = "read"
        return alert

class ReadState(AlertState):
    def handle(self, alert):
        alert.status = "snoozed"
        return alert

class SnoozedState(AlertState):
    def handle(self, alert):
        alert.status = "unread"
        return alert