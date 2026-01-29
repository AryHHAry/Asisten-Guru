# 📚 Asisten Guru

Platform digital untuk membantu guru dalam tugas administrasi dan pengajaran tanpa koneksi kementerian.

## 🎯 Visi dan Tujuan

**Asisten Guru** adalah tools yang dikembangkan untuk membantu guru personal dalam melengkapi tugas administrasi dan pengajaran tanpa perlu terhubung ke SaaS kementerian pendidikan. Dirancang khusus untuk daerah dengan sinyal terbatas, dengan optimasi lightweight dan pengolahan data lokal.

### Fokus Utama:
- ✅ Generator laporan bukti dukung kegiatan
- ✅ AI Lesson Plan (RPP) skema cepat
- ✅ Pengolah nilai dan analisis butir soal
- ✅ Bank kalimat deskripsi rapor otomatis

## ✨ Fitur Lengkap

### 1. 📄 Generator Laporan Bukti Dukung
Buat laporan kegiatan profesional dengan format PDF yang rapi, lengkap dengan:
- Input detail kegiatan (nama, tanggal, deskripsi)
- Upload dokumentasi foto (1-2 file)
- Tanda tangan digital kepala sekolah
- Header personal dengan NIP dan nama guru
- Output PDF siap cetak

### 2. 📚 AI Lesson Plan Skema Cepat
Generate rancangan pembelajaran (RPP) sesuai Kurikulum Merdeka:
- Pilih fase pembelajaran (A-F)
- Input mata pelajaran dan topik
- Atur alokasi waktu
- Target profil pelajar Pancasila
- Output RPP lengkap siap pakai

### 3. 📊 Pengolah Nilai & Analisis Butir Soal
Olah nilai siswa otomatis dengan fitur:
- Upload file CSV/Excel dengan data nilai
- Atur KKM/KKTP dan bobot penilaian
- Hitung nilai akhir otomatis
- Visualisasi distribusi nilai (bar chart)
- Identifikasi siswa remedial
- Statistik lengkap (rata-rata, tertinggi, terendah)
- Export hasil ke CSV/Excel

### 4. 📝 Bank Kalimat Deskripsi Rapor
Generate deskripsi rapor narasi berkualitas:
- Input nama siswa dan predikat
- Pilih kompetensi dan level capaian
- Generate deskripsi otomatis
- Mode batch untuk multiple siswa
- Export ke TXT/CSV

## 🚀 Cara Menggunakan

### Instalasi

1. **Clone atau download repository ini**
   ```bash
   git clone [repository-url]
   cd asisten-guru
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan aplikasi**
   ```bash
   streamlit run app.py
   ```

4. **Buka browser**
   - Aplikasi akan otomatis terbuka di browser
   - Atau akses manual: `http://localhost:8501`

### Penggunaan Aplikasi

1. **Pilih fitur** dari sidebar menu
2. **Isi parameter umum** (opsional):
   - NIP dan Nama Guru
   - Satuan Pendidikan
   - Tahun Ajaran & Semester
3. **Lengkapi input** sesuai fitur yang dipilih
4. **Klik tombol proses/generate**
5. **Download hasil** dalam format yang tersedia

## 📁 Struktur File

```
asisten-guru/
│
├── app.py                 # File utama aplikasi Streamlit
├── requirements.txt       # Dependencies Python
└── README.md             # Dokumentasi ini
```

## 🔧 Teknologi yang Digunakan

- **Python 3.9+** - Bahasa pemrograman utama
- **Streamlit** - Framework web app
- **Pandas** - Pengolahan data tabular
- **Matplotlib** - Visualisasi grafik
- **FPDF** - Generate PDF
- **Pillow** - Pengolahan gambar
- **OpenPyXL** - Manipulasi file Excel

## 📱 Optimasi untuk Daerah Sinyal Terbatas

Aplikasi ini didesain khusus untuk bekerja optimal di daerah dengan koneksi internet terbatas:

- ✅ **Lightweight**: Ukuran minimal, loading cepat
- ✅ **Offline Ready**: Semua proses dilakukan lokal
- ✅ **No External API**: Tidak butuh koneksi eksternal
- ✅ **Cache Data**: Input tersimpan otomatis
- ✅ **Minimalist UI**: Interface sederhana dan responsif
- ✅ **Mobile Friendly**: Dapat diakses dari smartphone

## ⚠️ Catatan Penting

**Hasil dari tools ini adalah estimasi dan template yang perlu disesuaikan dengan kondisi riil di kelas.**

Tools ini bukan pengganti penilaian profesional guru dan tidak boleh dijadikan satu-satunya dasar pengambilan keputusan. Selalu review dan sesuaikan output dengan:
- Kondisi aktual siswa
- Kebijakan sekolah
- Standar kurikulum yang berlaku
- Penilaian profesional guru

## 🔒 Lisensi dan Penggunaan

**Aplikasi ini BUKAN open-source** dan dikembangkan untuk penggunaan personal guru. 

- ❌ Tidak untuk redistribusi komersial
- ❌ Tidak untuk kolaborasi terbuka
- ✅ Untuk penggunaan personal guru
- ✅ Dapat dimodifikasi untuk kebutuhan sendiri

## 👨‍💻 Author

**Created by Ary HH**
- Email: aryhharyanto@proton.me
- Tahun: 2026
- Tujuan: Asisten tugas administrasi dan pengajaran guru

## 🆘 Troubleshooting

### Error saat install requirements
```bash
pip install --upgrade pip
pip install -r requirements.txt --break-system-packages
```

### Error saat jalankan streamlit
```bash
python -m streamlit run app.py
```

### Port 8501 sudah digunakan
```bash
streamlit run app.py --server.port 8502
```

### Error upload file
- Pastikan format file sesuai (CSV/Excel untuk nilai, JPG/PNG untuk foto)
- Ukuran file maksimal 5MB per file
- Cek kolom file Excel/CSV sesuai template

## 📞 Kontak dan Feedback

Untuk pertanyaan, bug report, atau saran perbaikan, silakan hubungi:
- Email: aryhharyanto@proton.me

## 🔄 Update History

### v1.0 (Januari 2026)
- ✅ Rilis pertama
- ✅ Fitur Generator Laporan
- ✅ Fitur AI Lesson Plan
- ✅ Fitur Pengolah Nilai
- ✅ Fitur Bank Deskripsi Rapor
- ✅ UI responsif dan mobile-friendly
- ✅ Optimasi untuk sinyal terbatas

---

**© 2026 Ary HH - Untuk asisten tugas guru**
