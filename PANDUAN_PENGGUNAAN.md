# 📖 Panduan Penggunaan Asisten Guru

Panduan lengkap menggunakan aplikasi **Asisten Guru** untuk memaksimalkan produktivitas dalam tugas administrasi dan pengajaran.

## 📚 Daftar Isi
1. [Persiapan Awal](#persiapan-awal)
2. [Fitur Generator Laporan](#fitur-generator-laporan)
3. [Fitur AI Lesson Plan](#fitur-ai-lesson-plan)
4. [Fitur Pengolah Nilai](#fitur-pengolah-nilai)
5. [Fitur Bank Deskripsi Rapor](#fitur-bank-deskripsi-rapor)
6. [Tips dan Trik](#tips-dan-trik)
7. [FAQ](#faq)

---

## 🚀 Persiapan Awal

### Instalasi Pertama Kali

1. **Install Python** (jika belum ada)
   - Download dari https://www.python.org/downloads/
   - Pilih versi 3.9 atau lebih baru
   - Centang "Add Python to PATH" saat instalasi

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Jalankan Aplikasi**
   ```bash
   streamlit run app.py
   ```

4. **Akses di Browser**
   - Otomatis terbuka: `http://localhost:8501`
   - Bookmark untuk akses cepat

### Parameter Umum (Opsional)

Setiap fitur memiliki parameter umum yang bisa diisi untuk personalisasi:
- **NIP Guru**: Nomor Induk Pegawai
- **Nama Guru**: Nama lengkap dengan gelar
- **Satuan Pendidikan**: Nama sekolah
- **Tahun Ajaran**: Default 2025/2026
- **Semester**: Ganjil atau Genap

**Catatan**: Semua parameter ini opsional dan akan digunakan untuk header dokumen.

---

## 📄 Fitur Generator Laporan

### Kapan Menggunakan?
- Dokumentasi kegiatan sekolah
- Laporan workshop/pelatihan
- Bukti dukung PKG/PKB
- Arsip kegiatan ekstrakurikuler

### Langkah-langkah:

#### 1. Isi Detail Kegiatan
```
Nama Kegiatan*: Pelatihan Kurikulum Merdeka
Tanggal*: 15 Januari 2026
Deskripsi*: Pelatihan implementasi Kurikulum Merdeka untuk guru 
            mata pelajaran IPA tingkat SMP se-Kota Bandung...
```

#### 2. Upload Foto (Opsional)
- Maksimal 2 foto
- Format: JPG, PNG
- Ukuran: Maksimal 5MB per file
- Tips: Gunakan foto landscape untuk hasil terbaik

#### 3. Input Pengesahan
```
Nama Kepala Sekolah*: Dr. H. Ahmad Subandi, M.Pd
```

#### 4. Generate PDF
- Klik tombol "📄 Generate Laporan PDF"
- Tunggu proses (5-10 detik)
- Download file PDF yang dihasilkan

### Contoh Output:
```
LAPORAN BUKTI DUKUNG KEGIATAN
SD Negeri 1 Bandung

NIP: 197805102006041001
Nama Guru: Ibu Siti Nurhaliza, S.Pd

DETAIL KEGIATAN
Nama Kegiatan: Pelatihan Kurikulum Merdeka
Tanggal: 15 Januari 2026
Deskripsi: [Deskripsi lengkap]

DOKUMENTASI KEGIATAN
[Foto 1]
[Foto 2]

Mengetahui,
Kepala Sekolah

Dr. H. Ahmad Subandi, M.Pd
```

---

## 📚 Fitur AI Lesson Plan

### Kapan Menggunakan?
- Menyusun RPP baru
- Referensi struktur pembelajaran
- Persiapan supervisi
- Dokumentasi mengajar

### Langkah-langkah:

#### 1. Pilih Fase Pembelajaran
```
Fase: E (Kelas 7-9 SMP)

Keterangan Fase:
- A: PAUD/TK (3-5 tahun)
- B: SD Kelas 1-2
- C: SD Kelas 3-4
- D: SD Kelas 5-6
- E: SMP Kelas 7-9
- F: SMA/SMK Kelas 10-12
```

#### 2. Input Detail Pembelajaran
```
Mata Pelajaran*: IPA
Topik/Materi*: Sistem Pencernaan Manusia
Alokasi Waktu*: 3 jam pelajaran (3 x 45 menit)
```

#### 3. Pilih Target Profil Pelajar Pancasila
Bisa pilih lebih dari satu:
- ✅ Beriman, Bertakwa kepada Tuhan YME, dan Berakhlak Mulia
- ✅ Bernalar Kritis
- ✅ Mandiri

#### 4. Generate Lesson Plan
- Klik "🎯 Generate Lesson Plan"
- Hasil muncul dalam format markdown
- Copy teks atau download (TXT/MD)

### Struktur Output:
```
# RANCANGAN PEMBELAJARAN (RPP)

## INFORMASI UMUM
## CAPAIAN PEMBELAJARAN
## TUJUAN PEMBELAJARAN
## KEGIATAN PEMBELAJARAN
   - Pendahuluan
   - Kegiatan Inti
   - Penutup
## ASESMEN
## PENGAYAAN DAN REMEDIAL
## REFLEKSI GURU
```

### Tips Penggunaan:
1. **Review dan Sesuaikan**: Output adalah template, sesuaikan dengan kondisi kelas
2. **Tambahkan Detail**: Isi bagian media pembelajaran, sumber belajar spesifik
3. **Refleksi Guru**: Isi setelah pembelajaran untuk evaluasi
4. **Simpan Dokumen**: Arsipkan untuk portofolio mengajar

---

## 📊 Fitur Pengolah Nilai

### Kapan Menggunakan?
- Menghitung nilai akhir siswa
- Analisis hasil ujian
- Identifikasi siswa remedial
- Laporan ke kepala sekolah/orang tua

### Persiapan Data:

#### Format File Excel/CSV
```
| Nama           | Skor Tugas | Skor Ujian |
|----------------|------------|------------|
| Andi Pratama   | 85         | 88         |
| Budi Santoso   | 75         | 70         |
| Citra Dewi     | 90         | 92         |
```

**Wajib ada 3 kolom**: Nama, Skor Tugas, Skor Ujian

### Langkah-langkah:

#### 1. Download Template (Opsional)
- Klik "📥 Download Template File"
- Pilih format CSV atau Excel
- Isi data sesuai template

#### 2. Upload File Data
- Klik "Upload File Nilai Siswa"
- Pilih file CSV atau Excel
- Preview data muncul otomatis

#### 3. Atur Parameter Penilaian
```
KKM/KKTP: 70
Bobot Tugas: 40%
Bobot Ujian: 60% (otomatis)
```

**Formula yang Digunakan**:
```
Nilai Akhir = (Skor Tugas × 40%) + (Skor Ujian × 60%)
```

#### 4. Simulasi Real-time (Opsional)
- Geser slider "Bobot Tugas"
- Lihat efek perubahan pada bobot ujian
- Berguna untuk eksperimen pembobotan optimal

#### 5. Proses Nilai
- Klik "🎯 Proses Nilai"
- Tunggu analisis selesai

### Output yang Dihasilkan:

#### 1. Statistik Ringkas
```
📊 Rata-rata Kelas: 78.50
📈 Nilai Tertinggi: 92.00
📉 Nilai Terendah: 65.00
✅ Persentase Kelulusan: 80%
```

#### 2. Tabel Nilai Lengkap
| Nama | Skor Tugas | Skor Ujian | Nilai Akhir | Predikat | Status |
|------|------------|------------|-------------|----------|---------|
| Andi | 85 | 88 | 87.00 | B | Lulus |
| Budi | 75 | 70 | 72.00 | C | Lulus |
| Citra | 90 | 92 | 91.40 | A | Lulus |

#### 3. Visualisasi Grafik
- **Distribusi Predikat**: Bar chart A, B, C, D, E
- **Status Kelulusan**: Perbandingan Lulus vs Remedial

#### 4. Rekomendasi Otomatis
```
⚠️ Terdapat 2 siswa yang memerlukan remedial:
- Deni Kurniawan (Nilai < 70)
- Eka Putri (Nilai < 70)

💡 Saran Tindak Lanjut:
- Lakukan analisis kesulitan belajar siswa
- Berikan pembelajaran remedial dengan metode berbeda
- Koordinasi dengan orang tua untuk pendampingan
```

#### 5. Export Hasil
- Download CSV: Untuk backup atau analisis lanjutan
- Download Excel: Untuk laporan atau presentasi

---

## 📝 Fitur Bank Deskripsi Rapor

### Kapan Menggunakan?
- Menulis rapor akhir semester
- Deskripsi capaian kompetensi
- Laporan perkembangan siswa
- Dokumentasi pembelajaran individual

### Langkah-langkah Single Generate:

#### 1. Input Informasi Siswa
```
Nama Siswa*: Ahmad Fauzi
Predikat Nilai*: A (90-100)
Kompetensi Dasar*: Memahami konsep ekosistem dan rantai makanan
Level Capaian*: Tinggi
```

**Panduan Predikat**:
| Predikat | Rentang | Deskripsi |
|----------|---------|-----------|
| A | 90-100 | Sangat Baik |
| B | 80-89 | Baik |
| C | 70-79 | Cukup |
| D | 60-69 | Kurang |
| E | <60 | Sangat Kurang |

**Level Capaian**:
- **Tinggi**: Menguasai sangat baik, bisa terapkan di berbagai konteks
- **Sedang**: Memahami konsep dasar, perlu latihan lebih
- **Rendah**: Masih perlu bimbingan intensif

#### 2. Generate Deskripsi
- Klik "✨ Generate Deskripsi"
- Hasil muncul dalam box hijau

#### 3. Contoh Output:
```
Nama: Ahmad Fauzi
Predikat: A
Kompetensi: Memahami konsep ekosistem dan rantai makanan

Deskripsi:
Ananda Ahmad Fauzi menunjukkan pemahaman yang sangat baik dalam 
memahami konsep ekosistem dan rantai makanan. Mampu menguasai 
konsep dengan sangat baik dan menerapkannya dalam berbagai konteks 
dengan hasil yang konsisten memuaskan.
```

#### 4. Copy atau Download
- Copy dari code box untuk paste ke aplikasi rapor
- Download TXT untuk arsip

### Batch Generate (Multiple Siswa):

#### 1. Persiapan File Batch
Format Excel/CSV:
| Nama | Predikat | Kompetensi | Level Capaian |
|------|----------|------------|---------------|
| Ahmad | A | Memahami ekosistem | tinggi |
| Budi | B | Memahami ekosistem | sedang |
| Citra | A | Memahami ekosistem | tinggi |

#### 2. Upload dan Generate
- Expand "📊 Generate Multiple (Batch)"
- Upload file batch
- Klik "🎯 Generate Semua Deskripsi"

#### 3. Output Batch
Tabel berisi semua deskripsi:
| Nama | Predikat | Kompetensi | Deskripsi |
|------|----------|------------|-----------|
| Ahmad | A | ... | Ananda Ahmad... |
| Budi | B | ... | Ananda Budi... |
| Citra | A | ... | Ananda Citra... |

#### 4. Download Hasil Batch
- Format CSV untuk import ke aplikasi rapor
- Bisa dibuka di Excel untuk edit manual

---

## 💡 Tips dan Trik

### Optimasi Workflow

#### 1. Generator Laporan
- **Siapkan foto terlebih dahulu** sebelum generate
- **Gunakan nama file yang jelas** untuk organisasi
- **Compress foto** jika ukuran >2MB untuk loading cepat
- **Simpan template deskripsi** untuk kegiatan berulang

#### 2. AI Lesson Plan
- **Copy template pertama** sebagai base untuk lesson plan serupa
- **Fokus pada 2-3 profil Pancasila** untuk pembelajaran efektif
- **Sesuaikan alokasi waktu** dengan realita kelas (biasanya kurang 10-15 menit)
- **Isi refleksi guru** setelah mengajar untuk evaluasi

#### 3. Pengolah Nilai
- **Buat template Excel** dengan rumus untuk data entry cepat
- **Backup file nilai** sebelum upload (copy paste)
- **Simulasikan bobot** sebelum finalisasi untuk fairness
- **Export ke Excel** untuk presentasi ke orang tua/kepala sekolah

#### 4. Bank Deskripsi Rapor
- **Gunakan batch mode** untuk efisiensi waktu
- **Review output** dan sesuaikan dengan observation lapangan
- **Simpan deskripsi bagus** untuk referensi semester depan
- **Kombinasikan dengan data kualitatif** lain

### Keyboard Shortcuts
- **Tab**: Pindah antar input field
- **Enter**: Submit form (di beberapa field)
- **Ctrl+C/Cmd+C**: Copy teks dari code box
- **F5**: Refresh halaman jika ada error

### Mengatasi Masalah Umum

#### Aplikasi Lambat
1. Tutup tab browser lain
2. Clear cache browser
3. Restart aplikasi: `Ctrl+C` di terminal, lalu `streamlit run app.py`

#### File Tidak Ter-upload
1. Cek format file (CSV/Excel/JPG/PNG)
2. Cek ukuran file (<5MB)
3. Cek struktur kolom (sesuai template)
4. Rename file (hilangkan karakter spesial)

#### Output Tidak Sesuai
1. Review input parameters
2. Cek ejaan dan format input
3. Sesuaikan output manual setelah generate
4. Gunakan template yang sudah proven

---

## ❓ FAQ (Frequently Asked Questions)

### Umum

**Q: Apakah aplikasi ini gratis?**
A: Ya, aplikasi ini gratis untuk penggunaan personal guru.

**Q: Apakah butuh internet?**
A: Tidak, semua proses dilakukan offline secara lokal.

**Q: Apakah data saya aman?**
A: Ya, semua data diproses di komputer lokal Anda, tidak ada upload ke server eksternal.

**Q: Bisakah digunakan di smartphone?**
A: Ya, interface responsif dan mobile-friendly. Akses melalui browser smartphone Anda.

### Teknis

**Q: Python version minimal?**
A: Python 3.9 atau lebih baru.

**Q: Error "ModuleNotFoundError"?**
A: Jalankan `pip install -r requirements.txt`

**Q: Port 8501 sudah digunakan?**
A: Gunakan port lain: `streamlit run app.py --server.port 8502`

**Q: Aplikasi crash/freeze?**
A: Restart dengan `Ctrl+C` lalu `streamlit run app.py`

### Fitur

**Q: Apakah RPP yang dihasilkan sudah final?**
A: Tidak, output adalah template yang perlu disesuaikan dengan kondisi kelas Anda.

**Q: Bisa ubah formula nilai?**
A: Saat ini menggunakan formula standar. Untuk custom formula, edit manual di Excel setelah export.

**Q: Maksimal berapa siswa di pengolah nilai?**
A: Tidak ada batasan hard limit, namun rekomendasi <100 siswa untuk performa optimal.

**Q: Deskripsi rapor bisa customize?**
A: Output bisa diedit manual setelah generate. Untuk custom template, bisa request ke developer.

### Troubleshooting

**Q: PDF tidak bisa di-generate?**
A: Pastikan library fpdf terinstall. Jalankan `pip install fpdf`

**Q: Foto tidak muncul di PDF?**
A: Pastikan format JPG/PNG dan ukuran <5MB. Gunakan foto landscape untuk hasil terbaik.

**Q: Excel tidak bisa dibaca?**
A: Pastikan format .xlsx (bukan .xls). Pastikan ada 3 kolom: Nama, Skor Tugas, Skor Ujian.

**Q: Chart tidak tampil?**
A: Pastikan matplotlib terinstall. Jalankan `pip install matplotlib`

---

## 📞 Kontak dan Support

Untuk pertanyaan lebih lanjut atau melaporkan bug:
- **Email**: aryhharyanto@proton.me
- **Response Time**: 1-3 hari kerja

### Saat Menghubungi, Sertakan:
1. Deskripsi masalah detail
2. Screenshot error (jika ada)
3. Langkah untuk reproduce masalah
4. Versi Python dan OS yang digunakan

---

## 📚 Resources Tambahan

### Referensi Kurikulum
- [Kurikulum Merdeka - Kemdikbud](https://kurikulum.kemdikbud.go.id/)
- [Profil Pelajar Pancasila](https://kurikulum.kemdikbud.go.id/profil-pelajar-pancasila/)

### Tutorial Streamlit
- [Streamlit Documentation](https://docs.streamlit.io/)
- [Streamlit Community Forum](https://discuss.streamlit.io/)

### Python Resources
- [Python Official Documentation](https://docs.python.org/3/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)

---

**© 2026 Ary HH - Untuk asisten tugas guru**

*Terima kasih telah menggunakan Asisten Guru! Semoga membantu meningkatkan efisiensi dan kualitas pengajaran Anda.* 🙏
