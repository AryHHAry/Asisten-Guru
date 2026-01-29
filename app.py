"""
Asisten Guru - Web App untuk Membantu Tugas Administrasi dan Pengajaran Guru
Created by Ary HH (aryhharyanto@proton.me)
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
import io
import base64
from fpdf import FPDF
from PIL import Image
import json

# Konfigurasi halaman
st.set_page_config(
    page_title="Asisten Guru",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# CSS untuk styling
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f4788;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 2rem;
    }
    .warning-box {
        background-color: #fff3cd;
        border-left: 5px solid #ffc107;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .info-box {
        background-color: #d1ecf1;
        border-left: 5px solid #17a2b8;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .success-box {
        background-color: #d4edda;
        border-left: 5px solid #28a745;
        padding: 1rem;
        margin: 1rem 0;
        border-radius: 5px;
    }
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #666;
        font-size: 0.9rem;
        border-top: 1px solid #ddd;
        margin-top: 3rem;
    }
    </style>
""", unsafe_allow_html=True)

# Fungsi untuk cache data
@st.cache_data
def load_default_settings():
    return {
        "tahun_ajaran": "2025/2026",
        "semester": "Genap",
        "kkm_default": 70,
        "bobot_tugas": 40,
        "bobot_ujian": 60
    }

# Fungsi untuk membuat PDF Laporan
class PDFLaporan(FPDF):
    def __init__(self, guru_info):
        super().__init__()
        self.guru_info = guru_info
        
    def header(self):
        self.set_font('Arial', 'B', 14)
        self.cell(0, 10, 'LAPORAN BUKTI DUKUNG KEGIATAN', 0, 1, 'C')
        if self.guru_info['sekolah']:
            self.set_font('Arial', '', 10)
            self.cell(0, 6, self.guru_info['sekolah'], 0, 1, 'C')
        self.ln(5)
        
    def footer(self):
        self.set_y(-15)
        self.set_font('Arial', 'I', 8)
        self.cell(0, 10, f'Halaman {self.page_no()}', 0, 0, 'C')

def generate_pdf_laporan(data, guru_info, foto_files):
    pdf = PDFLaporan(guru_info)
    pdf.add_page()
    
    # Informasi Guru
    pdf.set_font('Arial', '', 10)
    if guru_info['nip']:
        pdf.cell(50, 6, 'NIP', 0, 0)
        pdf.cell(5, 6, ':', 0, 0)
        pdf.cell(0, 6, guru_info['nip'], 0, 1)
    if guru_info['nama']:
        pdf.cell(50, 6, 'Nama Guru', 0, 0)
        pdf.cell(5, 6, ':', 0, 0)
        pdf.cell(0, 6, guru_info['nama'], 0, 1)
    
    pdf.cell(50, 6, 'Tahun Ajaran', 0, 0)
    pdf.cell(5, 6, ':', 0, 0)
    pdf.cell(0, 6, f"{guru_info['tahun_ajaran']} - {guru_info['semester']}", 0, 1)
    pdf.ln(5)
    
    # Detail Kegiatan
    pdf.set_font('Arial', 'B', 11)
    pdf.cell(0, 8, 'DETAIL KEGIATAN', 0, 1)
    pdf.set_font('Arial', '', 10)
    
    pdf.cell(50, 6, 'Nama Kegiatan', 0, 0)
    pdf.cell(5, 6, ':', 0, 0)
    pdf.multi_cell(0, 6, data['nama_kegiatan'])
    
    pdf.cell(50, 6, 'Tanggal', 0, 0)
    pdf.cell(5, 6, ':', 0, 0)
    pdf.cell(0, 6, data['tanggal'], 0, 1)
    
    pdf.cell(50, 6, 'Deskripsi', 0, 0)
    pdf.cell(5, 6, ':', 0, 0)
    pdf.multi_cell(0, 6, data['deskripsi'])
    pdf.ln(5)
    
    # Embed foto jika ada
    if foto_files:
        pdf.set_font('Arial', 'B', 11)
        pdf.cell(0, 8, 'DOKUMENTASI KEGIATAN', 0, 1)
        pdf.ln(2)
        
        for idx, foto in enumerate(foto_files):
            try:
                img = Image.open(foto)
                # Simpan sementara
                temp_path = f'/tmp/temp_foto_{idx}.jpg'
                img.save(temp_path, 'JPEG')
                
                # Hitung ukuran yang proporsional
                img_width = 80
                pdf.image(temp_path, x=pdf.get_x(), w=img_width)
                pdf.ln(5)
            except:
                pdf.cell(0, 6, f'[Foto {idx+1} tidak dapat dimuat]', 0, 1)
    
    pdf.ln(10)
    
    # Tanda tangan
    pdf.cell(0, 6, f"Mengetahui,", 0, 1)
    pdf.cell(0, 6, f"Kepala Sekolah", 0, 1)
    pdf.ln(15)
    pdf.cell(0, 6, f"{data['kepala_sekolah']}", 0, 1)
    
    return pdf.output(dest='S').encode('latin-1')

# Fungsi untuk generate lesson plan via AI prompt template
def generate_lesson_plan(data):
    """Generate lesson plan berdasarkan input"""
    
    fase_desc = {
        "A": "PAUD/TK (Usia 3-5 tahun)",
        "B": "Kelas 1-2 SD",
        "C": "Kelas 3-4 SD", 
        "D": "Kelas 5-6 SD",
        "E": "Kelas 7-9 SMP",
        "F": "Kelas 10-12 SMA/SMK"
    }
    
    lesson_plan = f"""
# RANCANGAN PEMBELAJARAN (RPP)

## INFORMASI UMUM
- **Fase**: {data['fase']} - {fase_desc.get(data['fase'], '')}
- **Mata Pelajaran**: {data['mapel']}
- **Topik/Materi**: {data['topik']}
- **Alokasi Waktu**: {data['alokasi_waktu']} jam pelajaran (@ 45 menit)
- **Target Profil Pelajar Pancasila**: {data['profil_pancasila']}

## CAPAIAN PEMBELAJARAN
Peserta didik mampu memahami dan menguasai {data['topik']} dengan mengembangkan karakter {data['profil_pancasila']}.

## TUJUAN PEMBELAJARAN
1. Peserta didik dapat memahami konsep dasar {data['topik']}
2. Peserta didik dapat menerapkan pemahaman dalam konteks nyata
3. Peserta didik mengembangkan nilai-nilai {data['profil_pancasila']}

## KEGIATAN PEMBELAJARAN

### Pendahuluan ({int(data['alokasi_waktu'] * 15)} menit)
- Salam, doa, dan presensi
- Apersepsi: Mengaitkan materi dengan pengalaman siswa
- Menyampaikan tujuan pembelajaran
- Motivasi: Menjelaskan manfaat mempelajari {data['topik']}

### Kegiatan Inti ({int(data['alokasi_waktu'] * 60)} menit)
1. **Stimulasi/Eksplorasi**
   - Guru menyajikan stimulus berupa gambar/video/kasus terkait {data['topik']}
   - Siswa mengamati dan mengidentifikasi konsep kunci

2. **Problem Statement**
   - Siswa merumuskan pertanyaan terkait {data['topik']}
   - Diskusi kelompok untuk mengidentifikasi masalah

3. **Pengumpulan Data**
   - Siswa mencari informasi dari berbagai sumber
   - Melakukan eksperimen/observasi sederhana (jika memungkinkan)

4. **Pengolahan Data**
   - Siswa menganalisis data yang dikumpulkan
   - Diskusi kelompok untuk menemukan solusi/kesimpulan

5. **Verifikasi**
   - Presentasi hasil diskusi kelompok
   - Guru memberikan klarifikasi dan penguatan

6. **Generalisasi**
   - Siswa membuat kesimpulan tentang {data['topik']}
   - Mengaitkan dengan nilai {data['profil_pancasila']}

### Penutup ({int(data['alokasi_waktu'] * 15)} menit)
- Refleksi: Siswa menyampaikan pembelajaran hari ini
- Kesimpulan bersama
- Evaluasi singkat (kuis/pertanyaan)
- Penugasan untuk pertemuan berikutnya
- Salam penutup

## ASESMEN
- **Diagnostik**: Pre-test/tanya jawab awal
- **Formatif**: Observasi selama kegiatan, diskusi kelompok
- **Sumatif**: Tes tertulis/praktik di akhir topik

## PENGAYAAN DAN REMEDIAL
- **Pengayaan**: Proyek lanjutan, pembahasan topik lebih mendalam
- **Remedial**: Pembelajaran ulang dengan metode berbeda, pendampingan individual

## REFLEKSI GURU
[Diisi setelah pembelajaran: Apa yang berhasil? Apa yang perlu diperbaiki?]

---
*Catatan: Rancangan ini dapat disesuaikan dengan kondisi kelas dan kebutuhan peserta didik*
"""
    
    return lesson_plan

# Fungsi untuk mengolah nilai
@st.cache_data
def proses_nilai(df, kkm, bobot_tugas, bobot_ujian):
    """Memproses nilai siswa dan memberikan analisis"""
    
    # Hitung nilai akhir
    df['Nilai Akhir'] = (df['Skor Tugas'] * bobot_tugas/100) + (df['Skor Ujian'] * bobot_ujian/100)
    df['Nilai Akhir'] = df['Nilai Akhir'].round(2)
    
    # Tentukan status
    df['Status'] = df['Nilai Akhir'].apply(lambda x: 'Lulus' if x >= kkm else 'Remedial')
    
    # Hitung predikat
    def get_predikat(nilai):
        if nilai >= 90: return 'A'
        elif nilai >= 80: return 'B'
        elif nilai >= 70: return 'C'
        elif nilai >= 60: return 'D'
        else: return 'E'
    
    df['Predikat'] = df['Nilai Akhir'].apply(get_predikat)
    
    # Analisis
    analisis = {
        'rata_rata': df['Nilai Akhir'].mean(),
        'nilai_tertinggi': df['Nilai Akhir'].max(),
        'nilai_terendah': df['Nilai Akhir'].min(),
        'jumlah_lulus': len(df[df['Status'] == 'Lulus']),
        'jumlah_remedial': len(df[df['Status'] == 'Remedial']),
        'persentase_lulus': (len(df[df['Status'] == 'Lulus']) / len(df) * 100),
        'siswa_remedial': df[df['Status'] == 'Remedial']['Nama'].tolist()
    }
    
    return df, analisis

# Fungsi untuk visualisasi nilai
def create_visualisasi_nilai(df):
    """Membuat visualisasi distribusi nilai"""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))
    
    # Distribusi predikat
    predikat_counts = df['Predikat'].value_counts().sort_index()
    ax1.bar(predikat_counts.index, predikat_counts.values, color=['#28a745', '#17a2b8', '#ffc107', '#fd7e14', '#dc3545'])
    ax1.set_xlabel('Predikat')
    ax1.set_ylabel('Jumlah Siswa')
    ax1.set_title('Distribusi Predikat Nilai')
    ax1.grid(axis='y', alpha=0.3)
    
    # Status kelulusan
    status_counts = df['Status'].value_counts()
    colors = ['#28a745' if status == 'Lulus' else '#dc3545' for status in status_counts.index]
    ax2.bar(status_counts.index, status_counts.values, color=colors)
    ax2.set_xlabel('Status')
    ax2.set_ylabel('Jumlah Siswa')
    ax2.set_title('Status Kelulusan')
    ax2.grid(axis='y', alpha=0.3)
    
    plt.tight_layout()
    return fig

# Fungsi untuk generate deskripsi rapor
def generate_deskripsi_rapor(nama, predikat, kompetensi, level_capaian):
    """Generate kalimat deskripsi rapor otomatis"""
    
    templates = {
        'A': {
            'tinggi': f"Ananda {nama} menunjukkan pemahaman yang sangat baik dalam {kompetensi}. Mampu menguasai konsep dengan sangat baik dan menerapkannya dalam berbagai konteks dengan hasil yang konsisten memuaskan.",
            'sedang': f"Ananda {nama} menunjukkan kemampuan yang baik dalam {kompetensi}. Sudah mampu memahami konsep dengan baik, namun perlu lebih banyak latihan untuk penerapan yang lebih kompleks.",
            'rendah': f"Ananda {nama} telah menunjukkan usaha yang baik dalam {kompetensi}. Memiliki potensi yang baik, perlu ditingkatkan dengan latihan yang lebih intensif."
        },
        'B': {
            'tinggi': f"Ananda {nama} cukup baik dalam {kompetensi}. Mampu memahami konsep dengan baik dan menerapkannya dalam konteks sederhana dengan hasil yang memuaskan.",
            'sedang': f"Ananda {nama} menunjukkan kemampuan cukup dalam {kompetensi}. Sudah mulai memahami konsep dasar, perlu bimbingan lebih lanjut untuk penguasaan yang lebih optimal.",
            'rendah': f"Ananda {nama} telah berusaha dalam {kompetensi}. Memerlukan perhatian dan bimbingan tambahan untuk mencapai penguasaan yang lebih baik."
        },
        'C': {
            'tinggi': f"Ananda {nama} sudah mulai memahami {kompetensi}. Dengan bimbingan yang tepat, diharapkan dapat meningkatkan pemahaman dan penerapannya.",
            'sedang': f"Ananda {nama} masih perlu bimbingan dalam {kompetensi}. Perlu latihan lebih intensif dan pendampingan untuk mencapai pemahaman yang lebih baik.",
            'rendah': f"Ananda {nama} perlu bimbingan khusus dalam {kompetensi}. Disarankan untuk mengikuti program remedial dan mendapat pendampingan intensif."
        }
    }
    
    # Default untuk predikat D dan E
    if predikat not in templates:
        return f"Ananda {nama} perlu perhatian dan bimbingan intensif dalam {kompetensi}. Disarankan untuk mengikuti program remedial khusus dan mendapat pendampingan dari guru dan orang tua."
    
    return templates[predikat].get(level_capaian, templates[predikat]['sedang'])

# ============= MAIN APP =============

def main():
    # Sidebar untuk navigasi
    with st.sidebar:
        st.image("https://via.placeholder.com/150x50/1f4788/ffffff?text=Asisten+Guru", use_container_width=True)
        st.markdown("---")
        
        menu = st.radio(
            "Pilih Fitur:",
            ["🏠 Beranda", "📄 Generator Laporan", "📚 AI Lesson Plan", "📊 Pengolah Nilai", "📝 Bank Deskripsi Rapor"],
            label_visibility="collapsed"
        )
        
        st.markdown("---")
        
        # Bahasa
        bahasa = st.selectbox("🌐 Bahasa", ["Indonesia", "English"], label_visibility="collapsed")
        
        st.markdown("---")
        st.markdown("""
        <div style='text-align: center; font-size: 0.8rem; color: #666;'>
        <strong>Asisten Guru</strong><br>
        v1.0<br>
        © 2026
        </div>
        """, unsafe_allow_html=True)
    
    # Parameter umum
    if menu != "🏠 Beranda":
        with st.expander("⚙️ Parameter Umum (Opsional)", expanded=False):
            col1, col2 = st.columns(2)
            with col1:
                nip = st.text_input("NIP Guru", placeholder="Kosongkan jika tidak perlu", help="Nomor Induk Pegawai")
                nama_guru = st.text_input("Nama Guru", placeholder="Kosongkan jika tidak perlu")
                sekolah = st.text_input("Satuan Pendidikan", placeholder="Nama Sekolah (opsional)")
            with col2:
                tahun_ajaran = st.text_input("Tahun Ajaran", value="2025/2026")
                semester = st.selectbox("Semester", ["Ganjil", "Genap"], index=1)
        
        guru_info = {
            'nip': nip if 'nip' in locals() else '',
            'nama': nama_guru if 'nama_guru' in locals() else '',
            'sekolah': sekolah if 'sekolah' in locals() else '',
            'tahun_ajaran': tahun_ajaran if 'tahun_ajaran' in locals() else '2025/2026',
            'semester': semester if 'semester' in locals() else 'Genap'
        }
    
    # ============= BERANDA =============
    if menu == "🏠 Beranda":
        st.markdown("<div class='main-header'>📚 Asisten Guru</div>", unsafe_allow_html=True)
        st.markdown("<div class='sub-header'>Platform Digital untuk Membantu Tugas Administrasi dan Pengajaran Guru</div>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class='info-box'>
        <h3>🎯 Visi dan Tujuan</h3>
        <p>Tools ini bertujuan membantu guru personal dalam tugas administrasi dan pengajaran tanpa koneksi kementerian, 
        untuk efisiensi dan kualitas pendidikan di daerah.</p>
        <p>Dirancang khusus untuk daerah dengan sinyal terbatas, dengan optimasi lightweight dan pengolahan data lokal.</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("## ✨ Fitur Utama")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("""
            ### 📄 Generator Laporan Bukti Dukung
            Buat laporan kegiatan profesional dengan format PDF yang rapi, lengkap dengan dokumentasi foto dan tanda tangan digital.
            
            ### 📚 AI Lesson Plan Skema Cepat
            Generate rancangan pembelajaran (RPP) sesuai kurikulum merdeka dalam hitungan detik, siap untuk digunakan atau disesuaikan.
            """)
        
        with col2:
            st.markdown("""
            ### 📊 Pengolah Nilai & Analisis
            Olah nilai siswa otomatis dengan visualisasi distribusi, identifikasi siswa remedial, dan analisis statistik lengkap.
            
            ### 📝 Bank Kalimat Deskripsi Rapor
            Generate deskripsi rapor narasi otomatis yang berkualitas dan sesuai dengan capaian siswa.
            """)
        
        st.markdown("---")
        
        st.markdown("""
        <div class='warning-box'>
        <strong>⚠️ Penting!</strong><br>
        Hasil dari tools ini adalah estimasi dan template yang perlu disesuaikan dengan kondisi riil di kelas. 
        Tools ini bukan pengganti penilaian profesional guru dan tidak boleh dijadikan satu-satunya dasar pengambilan keputusan.
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("## 🚀 Cara Menggunakan")
        st.markdown("""
        1. Pilih fitur yang ingin digunakan dari menu di sidebar kiri
        2. Isi parameter umum (opsional) seperti NIP, Nama, dan Sekolah
        3. Lengkapi input sesuai fitur yang dipilih
        4. Klik tombol proses/generate
        5. Download hasil dalam format yang tersedia (PDF/Excel/Teks)
        """)
        
        st.markdown("---")
        
        st.markdown("## 📱 Optimasi untuk Daerah Sinyal Terbatas")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info("✅ **Lightweight**\nUkuran minimal, loading cepat")
        with col2:
            st.info("✅ **Offline Ready**\nProses data lokal, tidak butuh internet")
        with col3:
            st.info("✅ **Cache Data**\nInput tersimpan otomatis")
    
    # ============= GENERATOR LAPORAN =============
    elif menu == "📄 Generator Laporan":
        st.markdown("## 📄 Generator Laporan Bukti Dukung Kegiatan")
        st.markdown("Buat laporan kegiatan profesional dengan format PDF yang rapi")
        
        st.markdown("### 📝 Detail Kegiatan")
        
        col1, col2 = st.columns([2, 1])
        with col1:
            nama_kegiatan = st.text_input("Nama Kegiatan*", placeholder="Contoh: Pelatihan Kurikulum Merdeka")
        with col2:
            tanggal = st.date_input("Tanggal Kegiatan*", value=datetime.now())
        
        deskripsi = st.text_area(
            "Deskripsi Kegiatan*",
            placeholder="Jelaskan kegiatan secara singkat dan jelas...",
            height=150
        )
        
        st.markdown("### 📸 Dokumentasi (Opsional)")
        foto_files = st.file_uploader(
            "Upload Foto Kegiatan (Maksimal 2 file)",
            type=['jpg', 'jpeg', 'png'],
            accept_multiple_files=True,
            help="Format: JPG, PNG. Ukuran maksimal 5MB per file"
        )
        
        if foto_files and len(foto_files) > 2:
            st.warning("⚠️ Maksimal 2 foto. Foto ketiga dan seterusnya akan diabaikan.")
            foto_files = foto_files[:2]
        
        st.markdown("### ✍️ Pengesahan")
        kepala_sekolah = st.text_input(
            "Nama Kepala Sekolah*",
            placeholder="Nama lengkap dengan gelar"
        )
        
        st.markdown("---")
        
        if st.button("📄 Generate Laporan PDF", type="primary", use_container_width=True):
            if not nama_kegiatan or not deskripsi or not kepala_sekolah:
                st.error("⚠️ Mohon lengkapi semua field yang wajib diisi (bertanda *)")
            else:
                with st.spinner("Membuat laporan PDF..."):
                    laporan_data = {
                        'nama_kegiatan': nama_kegiatan,
                        'tanggal': tanggal.strftime("%d %B %Y"),
                        'deskripsi': deskripsi,
                        'kepala_sekolah': kepala_sekolah
                    }
                    
                    try:
                        pdf_bytes = generate_pdf_laporan(laporan_data, guru_info, foto_files)
                        
                        st.success("✅ Laporan berhasil dibuat!")
                        
                        # Preview info
                        with st.expander("📋 Preview Informasi Laporan"):
                            st.write(f"**Kegiatan:** {nama_kegiatan}")
                            st.write(f"**Tanggal:** {tanggal.strftime('%d %B %Y')}")
                            st.write(f"**Jumlah Foto:** {len(foto_files) if foto_files else 0}")
                        
                        # Download button
                        st.download_button(
                            label="⬇️ Download Laporan PDF",
                            data=pdf_bytes,
                            file_name=f"Laporan_{nama_kegiatan.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.pdf",
                            mime="application/pdf",
                            use_container_width=True
                        )
                    except Exception as e:
                        st.error(f"❌ Terjadi kesalahan: {str(e)}")
    
    # ============= AI LESSON PLAN =============
    elif menu == "📚 AI Lesson Plan":
        st.markdown("## 📚 AI Lesson Plan Skema Cepat")
        st.markdown("Generate rancangan pembelajaran (RPP) sesuai Kurikulum Merdeka")
        
        col1, col2 = st.columns(2)
        
        with col1:
            fase = st.selectbox(
                "Fase Pembelajaran*",
                ["A", "B", "C", "D", "E", "F"],
                help="A: PAUD/TK | B: SD 1-2 | C: SD 3-4 | D: SD 5-6 | E: SMP | F: SMA/SMK"
            )
            
            mapel = st.text_input(
                "Mata Pelajaran*",
                placeholder="Contoh: Matematika, Bahasa Indonesia, IPA"
            )
        
        with col2:
            topik = st.text_input(
                "Topik/Materi*",
                placeholder="Contoh: Ekosistem dan Rantai Makanan"
            )
            
            alokasi_waktu = st.number_input(
                "Alokasi Waktu (Jam Pelajaran)*",
                min_value=1,
                max_value=10,
                value=2,
                help="1 jam pelajaran = 45 menit"
            )
        
        profil_pancasila = st.multiselect(
            "Target Profil Pelajar Pancasila*",
            [
                "Beriman, Bertakwa kepada Tuhan YME, dan Berakhlak Mulia",
                "Berkebinekaan Global",
                "Bergotong Royong",
                "Mandiri",
                "Bernalar Kritis",
                "Kreatif"
            ],
            help="Pilih satu atau lebih dimensi profil pelajar Pancasila"
        )
        
        st.markdown("---")
        
        if st.button("🎯 Generate Lesson Plan", type="primary", use_container_width=True):
            if not mapel or not topik or not profil_pancasila:
                st.error("⚠️ Mohon lengkapi semua field yang wajib diisi (bertanda *)")
            else:
                with st.spinner("Membuat rancangan pembelajaran..."):
                    lesson_data = {
                        'fase': fase,
                        'mapel': mapel,
                        'topik': topik,
                        'alokasi_waktu': alokasi_waktu,
                        'profil_pancasila': ", ".join(profil_pancasila)
                    }
                    
                    lesson_plan = generate_lesson_plan(lesson_data)
                    
                    st.success("✅ Lesson plan berhasil dibuat!")
                    
                    # Tampilkan hasil
                    st.markdown("### 📖 Hasil Rancangan Pembelajaran")
                    st.markdown(lesson_plan)
                    
                    # Download options
                    col1, col2 = st.columns(2)
                    with col1:
                        st.download_button(
                            label="⬇️ Download sebagai TXT",
                            data=lesson_plan,
                            file_name=f"RPP_{mapel}_{topik.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.txt",
                            mime="text/plain",
                            use_container_width=True
                        )
                    with col2:
                        st.download_button(
                            label="⬇️ Download sebagai MD",
                            data=lesson_plan,
                            file_name=f"RPP_{mapel}_{topik.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.md",
                            mime="text/markdown",
                            use_container_width=True
                        )
                    
                    st.info("💡 **Tips:** Anda dapat menyalin teks di atas dan menyesuaikan dengan kondisi kelas Anda")
    
    # ============= PENGOLAH NILAI =============
    elif menu == "📊 Pengolah Nilai":
        st.markdown("## 📊 Pengolah Nilai & Analisis Butir Soal")
        st.markdown("Upload data nilai siswa dan dapatkan analisis lengkap dengan visualisasi")
        
        st.markdown("### 📁 Upload Data Nilai")
        
        uploaded_file = st.file_uploader(
            "Upload File Nilai Siswa (CSV/Excel)*",
            type=['csv', 'xlsx', 'xls'],
            help="Format: Kolom harus berisi 'Nama', 'Skor Tugas', 'Skor Ujian'"
        )
        
        # Template download
        with st.expander("📥 Download Template File"):
            template_df = pd.DataFrame({
                'Nama': ['Andi Pratama', 'Budi Santoso', 'Citra Dewi', 'Deni Kurniawan', 'Eka Putri'],
                'Skor Tugas': [85, 75, 90, 70, 80],
                'Skor Ujian': [88, 70, 92, 65, 85]
            })
            
            st.dataframe(template_df, use_container_width=True)
            
            col1, col2 = st.columns(2)
            with col1:
                csv_template = template_df.to_csv(index=False).encode('utf-8')
                st.download_button(
                    "⬇️ Download Template CSV",
                    csv_template,
                    "template_nilai.csv",
                    "text/csv",
                    use_container_width=True
                )
            with col2:
                buffer = io.BytesIO()
                with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                    template_df.to_excel(writer, index=False, sheet_name='Data Nilai')
                st.download_button(
                    "⬇️ Download Template Excel",
                    buffer.getvalue(),
                    "template_nilai.xlsx",
                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    use_container_width=True
                )
        
        st.markdown("### ⚙️ Parameter Penilaian")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            kkm = st.number_input(
                "KKM/KKTP*",
                min_value=0,
                max_value=100,
                value=70,
                help="Kriteria Ketuntasan Minimal"
            )
        
        with col2:
            bobot_tugas = st.slider(
                "Bobot Tugas (%)*",
                min_value=0,
                max_value=100,
                value=40,
                help="Persentase bobot nilai tugas"
            )
        
        with col3:
            bobot_ujian = 100 - bobot_tugas
            st.metric("Bobot Ujian (%)", bobot_ujian)
        
        # Simulasi perubahan bobot
        with st.expander("🔄 Simulasi Perubahan Bobot (Real-time)"):
            st.info("Ubah slider bobot tugas di atas untuk melihat efek pada nilai akhir")
        
        st.markdown("---")
        
        if uploaded_file is not None:
            try:
                # Baca file
                if uploaded_file.name.endswith('.csv'):
                    df = pd.read_csv(uploaded_file)
                else:
                    df = pd.read_excel(uploaded_file)
                
                # Validasi kolom
                required_cols = ['Nama', 'Skor Tugas', 'Skor Ujian']
                if not all(col in df.columns for col in required_cols):
                    st.error(f"⚠️ File harus memiliki kolom: {', '.join(required_cols)}")
                else:
                    st.success(f"✅ File berhasil diupload! Jumlah siswa: {len(df)}")
                    
                    # Tampilkan preview
                    with st.expander("👀 Preview Data"):
                        st.dataframe(df, use_container_width=True)
                    
                    if st.button("🎯 Proses Nilai", type="primary", use_container_width=True):
                        with st.spinner("Memproses nilai dan membuat analisis..."):
                            # Proses nilai
                            df_hasil, analisis = proses_nilai(df, kkm, bobot_tugas, bobot_ujian)
                            
                            st.markdown("## 📊 Hasil Analisis Nilai")
                            
                            # Statistik ringkas
                            col1, col2, col3, col4 = st.columns(4)
                            with col1:
                                st.metric("Rata-rata Kelas", f"{analisis['rata_rata']:.2f}")
                            with col2:
                                st.metric("Nilai Tertinggi", f"{analisis['nilai_tertinggi']:.2f}")
                            with col3:
                                st.metric("Nilai Terendah", f"{analisis['nilai_terendah']:.2f}")
                            with col4:
                                st.metric("% Kelulusan", f"{analisis['persentase_lulus']:.1f}%")
                            
                            # Tabel hasil
                            st.markdown("### 📋 Tabel Nilai Siswa")
                            st.dataframe(df_hasil, use_container_width=True)
                            
                            # Visualisasi
                            st.markdown("### 📈 Visualisasi Distribusi Nilai")
                            fig = create_visualisasi_nilai(df_hasil)
                            st.pyplot(fig)
                            
                            # Rekomendasi
                            st.markdown("### 💡 Rekomendasi")
                            
                            if analisis['jumlah_remedial'] > 0:
                                st.warning(f"⚠️ Terdapat {analisis['jumlah_remedial']} siswa yang memerlukan remedial:")
                                for nama in analisis['siswa_remedial']:
                                    st.write(f"- {nama} (Nilai < {kkm})")
                                
                                st.info("**Saran Tindak Lanjut:**\n"
                                       "- Lakukan analisis kesulitan belajar siswa\n"
                                       "- Berikan pembelajaran remedial dengan metode berbeda\n"
                                       "- Koordinasi dengan orang tua untuk pendampingan di rumah")
                            else:
                                st.success("🎉 Semua siswa telah mencapai KKM! Pertahankan kualitas pembelajaran.")
                            
                            if analisis['rata_rata'] < kkm:
                                st.warning("📌 Rata-rata kelas masih di bawah KKM. Pertimbangkan untuk:\n"
                                          "- Evaluasi metode pembelajaran\n"
                                          "- Review tingkat kesulitan soal\n"
                                          "- Tambah aktivitas interaktif di kelas")
                            
                            # Export
                            st.markdown("### 💾 Export Hasil")
                            
                            col1, col2 = st.columns(2)
                            
                            with col1:
                                csv_hasil = df_hasil.to_csv(index=False).encode('utf-8')
                                st.download_button(
                                    "⬇️ Download Hasil (CSV)",
                                    csv_hasil,
                                    f"hasil_nilai_{datetime.now().strftime('%Y%m%d')}.csv",
                                    "text/csv",
                                    use_container_width=True
                                )
                            
                            with col2:
                                buffer = io.BytesIO()
                                with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
                                    df_hasil.to_excel(writer, index=False, sheet_name='Hasil Nilai')
                                st.download_button(
                                    "⬇️ Download Hasil (Excel)",
                                    buffer.getvalue(),
                                    f"hasil_nilai_{datetime.now().strftime('%Y%m%d')}.xlsx",
                                    "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                                    use_container_width=True
                                )
            
            except Exception as e:
                st.error(f"❌ Terjadi kesalahan saat membaca file: {str(e)}")
        else:
            st.info("📤 Silakan upload file nilai siswa untuk memulai analisis")
    
    # ============= BANK DESKRIPSI RAPOR =============
    elif menu == "📝 Bank Deskripsi Rapor":
        st.markdown("## 📝 Bank Kalimat Deskripsi Rapor")
        st.markdown("Generate deskripsi rapor narasi otomatis yang berkualitas")
        
        st.markdown("### 👨‍🎓 Informasi Siswa")
        
        col1, col2 = st.columns(2)
        
        with col1:
            nama_siswa = st.text_input("Nama Siswa*", placeholder="Contoh: Ahmad Fauzi")
            predikat = st.selectbox(
                "Predikat Nilai*",
                ["A", "B", "C", "D", "E"],
                help="A: 90-100 | B: 80-89 | C: 70-79 | D: 60-69 | E: <60"
            )
        
        with col2:
            kompetensi = st.text_input(
                "Kompetensi Dasar*",
                placeholder="Contoh: Memahami konsep ekosistem"
            )
            level_capaian = st.selectbox(
                "Level Capaian*",
                ["tinggi", "sedang", "rendah"],
                help="Seberapa dalam pemahaman siswa terhadap kompetensi"
            )
        
        st.markdown("---")
        
        # Batch generation
        with st.expander("📊 Generate Multiple (Batch)"):
            st.info("Upload file Excel/CSV dengan kolom: Nama, Predikat, Kompetensi, Level Capaian")
            batch_file = st.file_uploader("Upload File Batch", type=['csv', 'xlsx'], key='batch')
            
            if batch_file:
                try:
                    if batch_file.name.endswith('.csv'):
                        batch_df = pd.read_csv(batch_file)
                    else:
                        batch_df = pd.read_excel(batch_file)
                    
                    st.dataframe(batch_df.head(), use_container_width=True)
                    
                    if st.button("🎯 Generate Semua Deskripsi"):
                        if all(col in batch_df.columns for col in ['Nama', 'Predikat', 'Kompetensi', 'Level Capaian']):
                            hasil_batch = []
                            for _, row in batch_df.iterrows():
                                deskripsi = generate_deskripsi_rapor(
                                    row['Nama'],
                                    row['Predikat'],
                                    row['Kompetensi'],
                                    row['Level Capaian']
                                )
                                hasil_batch.append({
                                    'Nama': row['Nama'],
                                    'Predikat': row['Predikat'],
                                    'Kompetensi': row['Kompetensi'],
                                    'Deskripsi': deskripsi
                                })
                            
                            hasil_batch_df = pd.DataFrame(hasil_batch)
                            st.success(f"✅ Berhasil generate {len(hasil_batch)} deskripsi!")
                            st.dataframe(hasil_batch_df, use_container_width=True)
                            
                            # Download
                            csv_batch = hasil_batch_df.to_csv(index=False).encode('utf-8')
                            st.download_button(
                                "⬇️ Download Hasil Batch (CSV)",
                                csv_batch,
                                f"deskripsi_rapor_batch_{datetime.now().strftime('%Y%m%d')}.csv",
                                "text/csv"
                            )
                        else:
                            st.error("Format file tidak sesuai. Pastikan ada kolom: Nama, Predikat, Kompetensi, Level Capaian")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        
        st.markdown("---")
        
        if st.button("✨ Generate Deskripsi", type="primary", use_container_width=True):
            if not nama_siswa or not kompetensi:
                st.error("⚠️ Mohon lengkapi semua field yang wajib diisi (bertanda *)")
            else:
                with st.spinner("Membuat deskripsi rapor..."):
                    deskripsi = generate_deskripsi_rapor(nama_siswa, predikat, kompetensi, level_capaian)
                    
                    st.success("✅ Deskripsi rapor berhasil dibuat!")
                    
                    st.markdown("### 📄 Hasil Deskripsi")
                    st.markdown(f"""
                    <div class='success-box'>
                    <strong>Nama:</strong> {nama_siswa}<br>
                    <strong>Predikat:</strong> {predikat}<br>
                    <strong>Kompetensi:</strong> {kompetensi}<br><br>
                    <strong>Deskripsi:</strong><br>
                    {deskripsi}
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Copy to clipboard
                    st.code(deskripsi, language=None)
                    
                    # Download
                    st.download_button(
                        "⬇️ Download sebagai TXT",
                        deskripsi,
                        f"deskripsi_{nama_siswa.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.txt",
                        "text/plain",
                        use_container_width=True
                    )
                    
                    st.info("💡 **Tips:** Anda dapat menyalin teks di atas atau download untuk digunakan di aplikasi rapor Anda")
        
        # Panduan predikat
        with st.expander("📚 Panduan Predikat"):
            st.markdown("""
            | Predikat | Rentang Nilai | Deskripsi |
            |----------|---------------|-----------|
            | A | 90 - 100 | Sangat Baik |
            | B | 80 - 89 | Baik |
            | C | 70 - 79 | Cukup |
            | D | 60 - 69 | Kurang |
            | E | < 60 | Sangat Kurang |
            
            **Level Capaian:**
            - **Tinggi**: Menguasai dengan sangat baik, bisa menerapkan di berbagai konteks
            - **Sedang**: Memahami konsep dasar, perlu latihan lebih
            - **Rendah**: Masih memerlukan bimbingan intensif
            """)
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div class='footer'>
        <strong>Asisten Guru v1.0</strong><br>
        Created by Ary HH (aryhharyanto@proton.me)<br>
        © 2026 - Untuk asisten tugas guru<br>
        <small>Tools ini bukan open-source dan dikembangkan untuk penggunaan personal guru</small>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
