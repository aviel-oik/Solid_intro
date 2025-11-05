import O3.notifier

class EmailNotifier(O3.notifier.Notifier):

    @staticmethod
    def send(message):
        super().send(message)
        print("(MAil)")