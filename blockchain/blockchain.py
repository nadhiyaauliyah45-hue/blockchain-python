# blockchain/blockchain.py — janaSunrise/blockchain-python
#
# Mengelola rantai blok, pending transactions, dan metode mine().
# Menggabungkan modifikasi:
#   C1 - Difficulty Adjustment Dinamis
#   C2 - Statistik Mining Komprehensif
#   C3 - Hash Attempt Counter (mine_with_stats)

import hashlib
import time

from .block import Block
from .transaction import Transaction


class Blockchain:
    def __init__(self, difficulty=2, mining_reward=50):
        self.chain = []
        self.pending_transactions = []
        # MODIFIKASI (C1): difficulty awal lebih rendah agar bisa diadaptasi
        self.difficulty = difficulty
        self.mining_reward = mining_reward
        # MODIFIKASI (C1): target waktu per blok & interval penyesuaian
        self.target_block_time = 1.0   # target 1 detik per blok
        self.adjustment_interval = 5   # adjustment setiap 5 blok
        self._create_genesis_block()

    def _create_genesis_block(self):
        genesis = Block(0, [], "0" * 64)
        self.chain.append(genesis)

    def add_transaction(self, sender, recipient, amount):
        """MATDIS: Fungsi Matematika — menambah elemen ke multiset transaksi."""
        tx = Transaction(sender, recipient, amount)
        self.pending_transactions.append(tx)
        return tx

    def mine(self, miner_address):
        """
        MATDIS: Rekurensi — Proof of Work dalam mining.
        MATDIS: Kompleksitas Algoritma O(16^d) untuk difficulty d.
        """
        if not self.pending_transactions:
            return False
        reward_tx = Transaction("SYSTEM", miner_address, self.mining_reward)
        self.pending_transactions.append(reward_tx)
        new_block = Block(len(self.chain), self.pending_transactions, self.chain[-1].hash)
        new_block.proof_of_work(self.difficulty)
        self.chain.append(new_block)
        self.pending_transactions = []
        # MODIFIKASI (C1): sesuaikan difficulty setiap N blok
        self.adjust_difficulty()
        return new_block

    def is_valid_chain(self):
        """
        MATDIS: Logika Boolean — validasi konjungtif O(n).
        MATDIS: Kompleksitas Algoritma O(n).
        """
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]
            if current.hash != current.calculate_hash():
                return False
            if current.previous_hash != previous.hash:
                return False
        return True

    # ------------------------------------------------------------------
    # MODIFIKASI (C1): Difficulty Adjustment Dinamis
    # MATDIS: Fungsi Matematika — d: R -> N, fungsi penyesuaian difficulty
    # MATDIS: Rekurensi — d_(n+1) = f(d_n, t_actual, t_target)
    # ------------------------------------------------------------------
    def adjust_difficulty(self):
        if len(self.chain) < self.adjustment_interval + 1:
            return
        recent = self.chain[-self.adjustment_interval:]
        total_time = recent[-1].timestamp - recent[0].timestamp
        avg_time = total_time / self.adjustment_interval
        # MATDIS: Logika Boolean — kondisi penyesuaian naik atau turun
        if avg_time < self.target_block_time * 0.5:
            self.difficulty += 1                              # Terlalu cepat: naikkan difficulty
        elif avg_time > self.target_block_time * 2.0:
            self.difficulty = max(1, self.difficulty - 1)      # Terlalu lambat: turunkan

    # ------------------------------------------------------------------
    # MODIFIKASI (C2): Statistik Mining Komprehensif
    # MATDIS: Fungsi Matematika — statistik sebagai fungsi agregasi
    # ------------------------------------------------------------------
    def get_mining_stats(self):
        if len(self.chain) < 2:
            return {}
        block_times = []
        for i in range(1, len(self.chain)):
            dt = self.chain[i].timestamp - self.chain[i - 1].timestamp
            block_times.append(dt)
        return {
            "total_blocks": len(self.chain),
            "avg_block_time": sum(block_times) / len(block_times),
            "min_block_time": min(block_times),
            "max_block_time": max(block_times),
            "current_difficulty": self.difficulty,
            "total_transactions": sum(len(b.transactions) for b in self.chain),
        }

    # ------------------------------------------------------------------
    # MODIFIKASI (C3): Mining dengan Hash Attempt Counter
    # MATDIS: Rekurensi — T(n) = jumlah iterasi rekurens sebelum sukses
    # MATDIS: Kompleksitas Algoritma — O(16^d) ekspektasi
    # ------------------------------------------------------------------
    def mine_with_stats(self, miner_address):
        attempts = 0
        t_start = time.time()
        nonce = 0
        target = "0" * self.difficulty
        prev_hash = self.chain[-1].hash if self.chain else "0" * 64

        # MATDIS: Rekurensi — loop dengan relasi rekurensi nonce_(k+1) = nonce_k + 1
        while True:
            test_hash = hashlib.sha256(f"{prev_hash}{nonce}".encode()).hexdigest()
            attempts += 1
            if test_hash.startswith(target):
                break
            nonce += 1
        elapsed = time.time() - t_start

        print(f"Mining selesai: {attempts} percobaan dalam {elapsed:.3f}s")
        if elapsed > 0:
            print(f"Hash rate: {attempts/elapsed:.0f} hash/detik")
        return {"nonce": nonce, "attempts": attempts, "elapsed": elapsed}

    def chain_to_list(self):
        return [b.to_dict() for b in self.chain]
