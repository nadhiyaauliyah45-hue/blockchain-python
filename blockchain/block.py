# blockchain/block.py — janaSunrise/blockchain-python
#
# Mendefinisikan Block dengan Proof of Work (PoW); metode proof_of_work()
# mencari nonce yang menghasilkan hash dengan prefix '0' x difficulty.

import hashlib
import json
import time


class Block:
    def __init__(self, index, transactions, previous_hash, proof=0):
        self.index = index
        self.timestamp = time.time()
        self.transactions = transactions
        # MATDIS: Relasi — previous_hash menjamin keterkaitan antar blok
        self.previous_hash = previous_hash
        # MATDIS: Rekurensi — proof (nonce) ditemukan via iterasi rekursif
        self.proof = proof
        # MATDIS: Hash Function — hash dihitung dari semua field
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """MATDIS: Fungsi Matematika — h: Block -> {0,1}^256, SHA-256 collision-resistant."""
        block_string = json.dumps({
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": [
                tx.to_dict() if hasattr(tx, "to_dict") else tx for tx in self.transactions
            ],
            "previous_hash": self.previous_hash,
            "proof": self.proof,
        }, sort_keys=True)
        return hashlib.sha256(block_string.encode()).hexdigest()

    def proof_of_work(self, difficulty=4):
        """
        MATDIS: Rekurensi — T(n) = T(n-1) + O(1) sampai kondisi terpenuhi.
        MATDIS: Kompleksitas Algoritma — rata-rata O(16^difficulty) iterasi.
        MATDIS: Logika Boolean — kondisi loop: NOT H(data||nonce).startswith(target).
        """
        target = "0" * difficulty
        while not self.hash.startswith(target):
            self.proof += 1
            self.hash = self.calculate_hash()
        return self.hash

    def to_dict(self):
        return {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": [
                tx.to_dict() if hasattr(tx, "to_dict") else tx for tx in self.transactions
            ],
            "previous_hash": self.previous_hash,
            "proof": self.proof,
            "hash": self.hash,
        }

    def __repr__(self):
        return f"Block(index={self.index}, hash={self.hash[:12]}..., proof={self.proof})"
