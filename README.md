# DaunCerdas (prototipe Streamlit)

## Menjalankan
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```
PIN Mode Guru bawaan: `1234` (ubah: `DAUN_PIN=xxxx streamlit run app.py`).
Kamera di HP membutuhkan HTTPS atau localhost (deploy ke Streamlit Community Cloud sudah HTTPS).

## Struktur
- `leaf_cv.py` : pipeline CV klasik (kualitas foto, segmentasi, bentuk, tepi, tulang daun, kehijauan)
- `app.py`     : antarmuka (Jelajah, Kamera, Hasil, Bandingkan, Misi, Buku Saya, Mode Guru)
- `data.py`    : training model klasifikasi varietas daun dari subfolder lokal `data/`
- `leaf_variety.py` : pemuatan dan prediksi model varietas daun

## Catatan penting
- Ambang batas di `leaf_cv.py` adalah heuristik awal. Kalibrasi dengan foto daun asli sekolah Anda
  sebelum uji coba dan ukur akurasinya pada data uji terpisah.
- Deteksi tulang daun (terutama menyirip vs menjari) paling lemah; itu sebabnya UI menampilkan
  tingkat keyakinan dan meminta siswa menebak serta memverifikasi sendiri.
- Data hanya di memori sesi (tanpa akun, tanpa database).
- Dataset training dibaca dari `data/<nama-kelas>/*.(jpg|jpeg|png)`; satu subfolder
  digunakan sebagai satu kelas. Jalankan `python data.py` untuk training 3 epoch.
  Model hasil training disimpan di `models/leaf_variety_resnet18.pth`.
