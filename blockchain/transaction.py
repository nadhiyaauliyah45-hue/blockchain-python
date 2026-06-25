# blockchain/transaction.py — janaSunrise/blockchain-python
#
# Model transaksi dengan sender, recipient, amount.
# MATDIS: Fungsi Matematika — amount: Transaction -> R+ (bilangan real positif)


class Transaction:
    def __init__(self, sender, recipient, amount):
        self.sender = sender
        self.recipient = recipient
        self.amount = amount

    def to_dict(self):
        return {
            "sender": self.sender,
            "recipient": self.recipient,
            "amount": self.amount,
        }

    def __repr__(self):
        return f"Transaction({self.sender} -> {self.recipient}: {self.amount})"
