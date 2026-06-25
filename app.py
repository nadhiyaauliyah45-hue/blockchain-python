# app.py — Flask HTTP interface untuk blockchain-python
#
# Endpoint sesuai deskripsi "Cara Kerja Sistem" pada Laporan Bab III:
#   POST /transactions/new   -> tambah transaksi ke pending pool
#   GET  /mine                -> mulai Proof of Work, tambah blok baru
#   GET  /chain                -> lihat seluruh rantai blok
#   GET  /nodes/resolve        -> konsensus longest-chain antar node
#   GET  /stats                -> statistik mining (MODIFIKASI C2)
#
# Menjalankan:
#   pip install -r requirements.txt   (atau via Pipfile: pipenv install)
#   python app.py

import uuid

from flask import Flask, jsonify, request

from blockchain import Blockchain

app = Flask(__name__)

# Identitas unik untuk node ini (dipakai sebagai alamat penerima reward mining)
node_identifier = str(uuid.uuid4()).replace("-", "")

blockchain = Blockchain(difficulty=2, mining_reward=50)

# MATDIS: Graph — node_network = graph G=(V,E), V=nodes, E=koneksi P2P
nodes = set()

@app.route("/")
def index():
    return jsonify({
        "message": "Blockchain Python API",
        "endpoints": {
            "GET /chain": "Lihat seluruh blockchain",
            "GET /mine": "Mining blok baru",
            "GET /stats": "Statistik mining",
            "POST /transactions/new": "Tambah transaksi",
            "GET /nodes/resolve": "Konsensus"
        }
    }), 200

@app.route("/transactions/new", methods=["POST"])
def new_transaction():
    values = request.get_json(force=True) or {}
    required = ("sender", "recipient", "amount")
    if not all(k in values for k in required):
        return jsonify({"message": "Field tidak lengkap"}), 400

    blockchain.add_transaction(values["sender"], values["recipient"], values["amount"])
    response = {"message": f"Transaksi akan ditambahkan ke blok {len(blockchain.chain)}"}
    return jsonify(response), 201


@app.route("/mine", methods=["GET"])
def mine():
    block = blockchain.mine(node_identifier)
    if block is False:
        return jsonify({"message": "Tidak ada transaksi pending untuk di-mine"}), 400

    response = {
        "message": "Blok baru berhasil di-mine",
        "index": block.index,
        "hash": block.hash,
        "previous_hash": block.previous_hash,
        "proof": block.proof,
        "difficulty": blockchain.difficulty,
    }
    return jsonify(response), 200


@app.route("/chain", methods=["GET"])
def full_chain():
    response = {
        "chain": blockchain.chain_to_list(),
        "length": len(blockchain.chain),
        "valid": blockchain.is_valid_chain(),
    }
    return jsonify(response), 200


@app.route("/stats", methods=["GET"])
def stats():
    """MODIFIKASI (C2): Statistik mining komprehensif."""
    return jsonify(blockchain.get_mining_stats()), 200


@app.route("/nodes/register", methods=["POST"])
def register_nodes():
    values = request.get_json(force=True) or {}
    new_nodes = values.get("nodes")
    if not new_nodes:
        return jsonify({"message": "Daftar node tidak valid"}), 400
    for node in new_nodes:
        nodes.add(node)
    return jsonify({"message": "Node baru ditambahkan", "total_nodes": list(nodes)}), 201


@app.route("/nodes/resolve", methods=["GET"])
def consensus():
    """
    Konsensus longest-chain rule sederhana antar node.
    MATDIS: Logika Boolean — pilih rantai valid dengan panjang maksimum.
    """
    # Implementasi penuh memerlukan HTTP request ke setiap node (lihat client/client.py).
    # Di sini disediakan kerangka fungsi agar mudah dikembangkan.
    response = {
        "message": "Rantai sudah merupakan rantai otoritatif (belum ada node lain terdaftar)"
        if not nodes else "Resolusi konsensus memerlukan koneksi aktif ke node terdaftar",
        "chain_length": len(blockchain.chain),
    }
    return jsonify(response), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
