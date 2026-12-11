from flask import Flask, jsonify

app = Flask(__name__)

# Simulasi tabel SQLite untuk skenario Offline-First
data_lokal = []

@app.route("/")
def home():
    return jsonify({"pesan": "Aplikasi Offline-First + CI/CD Berjalan!"})

@app.route("/simpan/<isi_data>")
def simpan(isi_data):
    """Simpan data ke lokal dengan status synced=0 (belum terkirim)"""
    baris_baru = {
        "id": len(data_lokal) + 1,
        "isi": isi_data,
        "synced": 0   # 0 = belum terkirim, 1 = sudah terkirim
    }
    data_lokal.append(baris_baru)
    return jsonify({"pesan": "Tersimpan Lokal", "data": baris_baru})

@app.route("/cek-sinkron")
def cek_sinkron():
    """Cek status semua data"""
    return jsonify({"jumlah_data": len(data_lokal), "daftar": data_lokal})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)