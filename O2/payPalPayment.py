import O2.payment

class PayPalPayment(O2.payment.Payment):

    @staticmethod
    def pay(amount):
        super().pay(amount)
        print("Payment with paypal")