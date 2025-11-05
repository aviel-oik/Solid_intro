import O3.notifier

class PushNotifier(O3.notifier.Notifier):

    @staticmethod
    def send(message):
        super().send(message)
        print("(PUSH)")

