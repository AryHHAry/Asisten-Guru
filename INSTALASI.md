# 🚀 Panduan Instalasi Asisten Guru

Panduan cepat untuk menginstall dan menjalankan aplikasi Asisten Guru.

## ⚡ Quick Start (3 Langkah)

### 1️⃣ Install Python
- Download Python 3.9+ dari https://www.python.org/downloads/
- ✅ Centang "Add Python to PATH" saat instalasi
- Verify: Buka terminal/cmd, ketik `python --version`

### 2️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```

Jika error, coba:
```bash
pip install -r requirements.txt --break-system-packages
```

### 3️⃣ Jalankan Aplikasi
```bash
streamlit run app.py
```

Aplikasi akan otomatis terbuka di browser: `http://localhost:8501`

---

## 📋 Struktur File yang Dibutuhkan

Pastikan semua file ini ada di folder yang sama:

```
asisten-guru/
├── app.py                    # File utama aplikasi
├── requirements.txt          # Dependencies
├── README.md                 # Dokumentasi utama
├── PANDUAN_PENGGUNAAN.md     # Panduan lengkap
├── .gitignore                # Git ignore file
└── .streamlit/
    └── config.toml           # Konfigurasi Streamlit
```

---

## 🔧 Dependencies yang Diinstall

File `requirements.txt` berisi:
- **streamlit**: Framework web app
- **pandas**: Pengolahan data tabular
- **numpy**: Komputasi numerik
- **matplotlib**: Visualisasi grafik
- **fpdf**: Generate PDF
- **Pillow**: Pengolahan gambar
- **openpyxl**: Manipulasi Excel

---

## 🐛 Troubleshooting

### Error: "python not found"
**Solusi**: Install Python atau tambahkan ke PATH
```bash
# Windows: Reinstall Python dengan opsi "Add to PATH"
# Mac: brew install python3
# Linux: sudo apt-get install python3
```

### Error: "pip not found"
**Solusi**:
```bash
python -m ensurepip --upgrade
```

### Error: "ModuleNotFoundError"
**Solusi**: Install ulang dependencies
```bash
pip install -r requirements.txt --force-reinstall
```

### Error: "Port 8501 already in use"
**Solusi**: Gunakan port lain
```bash
streamlit run app.py --server.port 8502
```

### Aplikasi lambat/freeze
**Solusi**: Restart aplikasi
1. Tekan `Ctrl+C` di terminal
2. Jalankan ulang: `streamlit run app.py`

---

## 💡 Tips

### Auto-reload saat coding
Streamlit otomatis reload saat ada perubahan file. Tinggal refresh browser.

### Akses dari device lain (same network)
```bash
streamlit run app.py --server.address 0.0.0.0
```
Akses dari device lain: `http://[IP-komputer]:8501`

### Bookmark untuk akses cepat
Setelah aplikasi running, bookmark `http://localhost:8501` di browser.

---

## 📱 Akses dari Smartphone

1. Pastikan smartphone dan laptop di network WiFi yang sama
2. Cari IP address laptop:
   - Windows: `ipconfig` (cari IPv4 Address)
   - Mac/Linux: `ifconfig` atau `ip addr`
3. Di laptop, jalankan:
   ```bash
   streamlit run app.py --server.address 0.0.0.0
   ```
4. Di smartphone browser, buka:
   ```
   http://[IP-laptop]:8501
   ```

---

## ✅ Verifikasi Instalasi Berhasil

Jika instalasi berhasil, Anda akan melihat:

1. **Di Terminal**:
   ```
   You can now view your Streamlit app in your browser.
   Local URL: http://localhost:8501
   Network URL: http://192.168.x.x:8501
   ```

2. **Di Browser**:
   - Halaman beranda "Asisten Guru"
   - Menu sidebar dengan 5 fitur
   - Tampilan responsif dan clean

---

## 🔄 Update Aplikasi

Jika ada update di future:

1. Download file terbaru
2. Replace file yang ada
3. Install dependencies baru (jika ada):
   ```bash
   pip install -r requirements.txt --upgrade
   ```
4. Restart aplikasi

---

## 🆘 Butuh Bantuan?

- **Email**: aryhharyanto@proton.me
- **Include**: Screenshot error, OS yang digunakan

---

**© 2026 Ary HH - Untuk asisten tugas guru**
