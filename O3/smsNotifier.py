import O3.notifier

class SMSNotifier(O3.notifier.Notifier):

    @staticmethod
    def send(message):
        super().send(message)
        print("(SMS)")