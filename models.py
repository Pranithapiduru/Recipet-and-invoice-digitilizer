class Receipt:
    def __init__(self, merchant, date, total):
        self.merchant = merchant
        self.date = date
        self.total = total


class Item:
    def __init__(self, receipt_id, name, quantity, price):
        self.receipt_id = receipt_id
        self.name = name
        self.quantity = quantity
        self.price = price
