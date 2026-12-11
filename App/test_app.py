import pytest
from app.app import app

@pytest.fixture
def klien_uji():
    app.config['TESTING'] = True
    with app.test_client() as klien:
        yield klien

def test_simpan_data_status_belum_terkirim(klien_uji):
    """✅ Skenario Negatif: Saat simpan offline, synced HARUS tetap 0"""
    res = klien_uji.get("/simpan/CatatanUji")
    data = res.get_json()
    
    assert res.status_code == 200
    assert data["data"]["synced"] == 0, "❌ KESALAHAN: Status langsung terkirim padahal belum ada koneksi!"

def test_halaman_utama(klien_uji):
    res = klien_uji.get("/")
    assert res.status_code == 200
