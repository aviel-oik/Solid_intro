class InvoicePrinter:

    @staticmethod
    def print_invoice(order):
        for item in order.items:
            print(item)

