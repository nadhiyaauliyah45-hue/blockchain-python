# client/client.py — HTTP client untuk blockchain-python
#
# Contoh penggunaan client untuk berbicara dengan node Flask (app.py).
#
# Menjalankan (pastikan app.py sudah berjalan di terminal lain):
#   python -m client.client

import requests

BASE_URL = "http://127.0.0.1:5000"


def kirim_transaksi(sender, recipient, amount):
    payload = {"sender": sender, "recipient": recipient, "amount": amount}
    r = requests.post(f"{BASE_URL}/transactions/new", json=payload)
    print("new_transaction:", r.status_code, r.json())
    return r.json()


def mine():
    r = requests.get(f"{BASE_URL}/mine")
    print("mine:", r.status_code, r.json())
    return r.json()


def lihat_chain():
    r = requests.get(f"{BASE_URL}/chain")
    print("chain length:", r.json().get("length"))
    return r.json()


def lihat_stats():
    r = requests.get(f"{BASE_URL}/stats")
    print("stats:", r.json())
    return r.json()


if __name__ == "__main__":
    kirim_transaksi("Andi", "Budi", 25)
    mine()
    lihat_chain()
    lihat_stats()
