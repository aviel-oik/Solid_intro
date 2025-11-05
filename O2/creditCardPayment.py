import O2.payment

class CreditCardPayment(O2.payment.Payment):

    @staticmethod
    def pay(amount):
        super().pay(amount)
        print("Payment with credit card")