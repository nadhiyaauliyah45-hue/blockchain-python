# blockchain-python

Implementasi blockchain Python yang lebih lengkap dengan mekanisme Proof of Work
(PoW), transaksi terstruktur, dan antarmuka Flask HTTP. Direkonstruksi untuk
keperluan tugas Analisis Repository GitHub — Matematika Diskrit.

Repository asli: [janaSunrise/blockchain-python](https://github.com/janaSunrise/blockchain-python)

## Struktur Folder

```
blockchain-python/
├── blockchain/
│   ├── __init__.py
│   ├── block.py          # Kelas Block dengan PoW
│   ├── blockchain.py     # Kelas Blockchain utama
│   └── transaction.py    # Kelas Transaction
├── client/
│   ├── __init__.py
│   └── client.py         # HTTP client
├── app.py                # Flask HTTP server (endpoint REST API)
├── config.ini             # Konfigurasi difficulty dan reward
├── Pipfile                 # Dependency management
└── README.md
```

## Endpoint API

| Method | Endpoint | Keterangan |
|---|---|---|
| POST | `/transactions/new` | Tambah transaksi ke pending pool |
| GET | `/mine` | Mulai Proof of Work, tambah blok baru |
| GET | `/chain` | Lihat seluruh rantai blok |
| GET | `/stats` | Statistik mining (rata-rata waktu, dsb.) |
| POST | `/nodes/register` | Daftarkan node P2P baru |
| GET | `/nodes/resolve` | Konsensus longest-chain antar node |

## Modifikasi

- **C1** — Difficulty Adjustment Dinamis: `adjust_difficulty()` menyesuaikan
  tingkat kesulitan PoW berdasarkan rata-rata waktu mining aktual.
- **C2** — Statistik Mining Komprehensif: `get_mining_stats()`.
- **C3** — Hash Attempt Counter: `mine_with_stats()` mencatat jumlah percobaan hash.

## Cara Menjalankan

```bash
pip install flask requests
python app.py
# di terminal lain:
python -m client.client
```
