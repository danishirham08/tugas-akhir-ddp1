# 📚 [Nama Aplikasi] — Smart Task, Time Tracker & Group Study Manager

Aplikasi manajemen tugas kuliah berbasis **Streamlit** yang membantu mahasiswa memecah tugas besar menjadi subtugas terjadwal, menjaga fokus dengan teknik Pomodoro, melatih akurasi estimasi waktu pengerjaan, serta memantau kontribusi kerja kelompok secara transparan.

---

## ✨ Fitur Utama

* **Manajemen Tugas & Auto-Scheduler:** Pengelolaan tugas (CRUD) berdasarkan mata kuliah dan jenis tugas, pemecah tugas otomatis lengkap dengan pembagian *deadline* antara, serta filter **"3 Prioritas Hari Ini"**.
* **Timer Pomodoro & Time Tracker:** Pengatur sesi fokus (20–45 menit) dan jeda istirahat yang otomatis mencatat durasi pengerjaan aktual ke database.
* **Estimation Coach:** Menganalisis riwayat pengerjaan untuk menghitung *koefisien meleset* tiap jenis tugas dan memberikan rekomendasi estimasi waktu yang lebih realistis saat membuat tugas baru.
* **Group Mode & Analitik Mingguan:** Papan kontribusi kelompok (PIC, status, persentase kontribusi), generator laporan mingguan otomatis, serta visualisasi grafik analitik interaktif.

---

## 🛠️ Teknologi yang Digunakan

* **Bahasa Pemrograman:** Python 3.9+
* **Framework UI:** Streamlit
* **Penyimpanan Data:** SQLite / JSON
* **Visualisasi Data:** Plotly / Matplotlib
* **Manipulasi Waktu:** Python `datetime`

---

## 📁 Struktur Proyek

```text
├── app.py              # Entry point aplikasi & integrasi navigasi utama Streamlit
├── database.py         # Skema penyimpanan data & operasi CRUD (SQLite/JSON)
├── scheduler.py        # Algoritma pemecah tugas, deadline antara, & filter prioritas
├── pomodoro.py         # Fitur Timer Pomodoro & pencatatan waktu aktual ke database
├── estimator.py        # Algoritma Estimation Coach & perhitungan koefisien meleset
├── group_report.py     # Papan kontribusi kelompok, laporan mingguan, & grafik analitik
├── requirements.txt    # Daftar dependensi library Python
└── README.md           # Dokumentasi proyek
```

---

## 🚀 Cara Instalasi & Menjalankan Aplikasi

1. **Clone repositori ini:**
   ```bash
   git clone [https://github.com/](https://github.com/)[username]/[nama-repo].git
   cd [nama-repo]
   ```

2. **Buat dan aktifkan *virtual environment* (opsional namun disarankan):**
   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Instal seluruh dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```

---

## 👥 Pembagian Tugas Tim

| Anggota | Peran | Modul / File | Fokus Utama |
| :--- | :--- | :--- | :--- |
| **[Nama Anggota A]** | Data & Auto-Scheduler | `database.py`, `scheduler.py` | Skema data, CRUD, pemecah tugas otomatis, filter prioritas, & form input cepat |
| **[Nama Anggota B]** | Time Tracker & Estimation Coach | `pomodoro.py`, `estimator.py` | Timer Pomodoro, pencatatan waktu aktual, kalkulasi koefisien meleset, & UI fokus |
| **[Nama Anggota C]** | Group Mode, Laporan & UI Utama | `group_report.py`, `app.py` | Papan kontribusi kelompok, laporan mingguan, grafik analitik, integrasi UI, & dokumentasi |

### Detail Tanggung Jawab

#### 1. Anggota A — *Data & Auto-Scheduler* (`database.py`, `scheduler.py`)
* Merancang skema penyimpanan data (SQLite/JSON) untuk tugas, subtugas, dan kategori.
* Membuat fitur CRUD tugas dengan kategori mata kuliah & jenis tugas kuliah.
* Membangun algoritma **Pemecah Tugas** & pembagian **Deadline Antara Otomatis** (`datetime`).
* Membuat logika filter **"3 Prioritas Hari Ini"**.
* Mendesain form input tugas cepat di Streamlit.

#### 2. Anggota B — *Time Tracker & Estimation Coach* (`pomodoro.py`, `estimator.py`)
* Membangun fitur **Timer Pomodoro** (sesi fokus 20–45 menit + jeda istirahat).
* Membuat sistem pencatat waktu aktual pengerjaan tugas ke database.
* Menulis algoritma **Estimation Coach** untuk menghitung *koefisien meleset* tiap jenis tugas.
* Menghubungkan rekomendasi estimasi realistis ke form input tugas.
* Mendesain antarmuka halaman fokus & indikator estimasi vs aktual.

#### 3. Anggota C — *Group Mode, Laporan & UI Utama* (`group_report.py`, `app.py`)
* Membangun **Papan Kontribusi Kelompok** (pembagian PIC, status, persentase kontribusi).
* Membuat generator **Laporan Mingguan Otomatis** (tugas selesai, jam fokus, akurasi estimasi).
* Membuat visualisasi grafik analitik menggunakan Plotly/Matplotlib.
* Mengintegrasikan seluruh modul ke navigasi utama Streamlit.
* Menyusun dokumentasi `README.md` dan `requirements.txt` di GitHub.
