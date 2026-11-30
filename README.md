# 🖥️ Lorem Ipsum — Desktop Overlay To-Do List, Pomodoro & Study Manager

Aplikasi manajemen tugas kuliah berbasis **Desktop Overlay** (*always-on-top* & ringan) yang dibangun menggunakan **Python** dan **PyWebView**. Dirancang agar selalu mudah diakses di layar desktop untuk membantu mahasiswa memecah tugas besar menjadi subtugas terjadwal, menjaga fokus dengan teknik Pomodoro, melatih akurasi estimasi waktu pengerjaan, serta memantau kontribusi kerja kelompok secara transparan.

## ✨ Fitur Utama

* **Desktop Overlay Mode:** Tampilan jendela melayang (*frameless* & *always-on-top*) yang ringkas sehingga daftar prioritas dan timer tetap terlihat tanpa mengganggu jendela kerja utama.

* **Manajemen Tugas & Auto-Scheduler:** Pengelolaan tugas (CRUD) berdasarkan mata kuliah dan jenis tugas, pemecah tugas otomatis lengkap dengan pembagian *deadline* antara, serta filter **"3 Prioritas Hari Ini"**.

* **Timer Pomodoro & Time Tracker:** Pengatur sesi fokus (20–45 menit) dan jeda istirahat di widget overlay yang otomatis mencatat durasi pengerjaan aktual ke database.

* **Estimation Coach:** Menganalisis riwayat pengerjaan untuk menghitung *koefisien meleset* tiap jenis tugas dan memberikan rekomendasi estimasi waktu yang lebih realistis saat membuat tugas baru.

* **Group Mode & Analitik Mingguan:** Papan kontribusi kelompok (PIC, status, persentase kontribusi), generator laporan mingguan otomatis, serta visualisasi grafik analitik interaktif.

## 🛠️ Tech Stack

* **Backend & Logic:** Python 3.9+

* **Desktop Window & Bridge:** PyWebView (`pywebview`) — menghubungkan fungsi Python langsung ke antarmuka web melalui *JS-Python API Bridge*

* **Frontend (Overlay UI):** HTML5, CSS3 (Tailwind CSS), & Vanilla JavaScript

* **Penyimpanan Data:** SQLite (`sqlite3`) / JSON

* **Visualisasi Grafik:** Chart.js / Plotly

* **Utilitas Desktop (Opsional):** `pystray` (ikon *system tray*) & `pynput` (*global hotkey* untuk *show/hide* overlay)

## 📁 Struktur Proyek

```
├── app.py                  # Entry point PyWebView, konfigurasi jendela overlay, & API bridge
├── database.py             # Skema penyimpanan data & operasi CRUD (SQLite/JSON)
├── scheduler.py            # Algoritma pemecah tugas, deadline antara, & filter prioritas
├── pomodoro.py             # Fitur Timer Pomodoro & pencatatan waktu aktual ke database
├── estimator.py            # Algoritma Estimation Coach & perhitungan koefisien meleset
├── group_report.py         # Papan kontribusi kelompok, laporan mingguan, & olah data analitik
├── ui/                     # Antarmuka Desktop Overlay (Frontend)
│   ├── index.html          # Struktur tampilan utama overlay (Compact & Expanded view)
│   ├── style.css           # Styling modern, transparan/dark mode, & animasi UI
│   └── app.js              # Logika interaksi UI & pemanggilan fungsi Python (pywebview.api)
├── requirements.txt        # Daftar dependensi library Python
└── README.md               # Dokumentasi proyek

```

## 🚀 Cara Instalasi & Menjalankan Aplikasi

### Prasyarat Sistem

* **Python 3.9** atau versi lebih baru.

* **Windows:** Microsoft Edge WebView2 Runtime (umumnya sudah terinstal bawaan di Windows 10/11).

* **macOS / Linux:** WebKitGTK (bawaan di macOS; untuk Linux berbasis Ubuntu/Debian dapat menginstal `python3-gi python3-gi-cairo gir1.2-webkit2-4.0`).

### Langkah Instalasi

1. **Clone repositori ini:**

   ```
   git clone https://github.com/[username]/[nama-repo].git
   cd [nama-repo]
   
   ```

2. **Buat dan aktifkan *virtual environment* (disarankan):**

   ```
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS/Linux
   source venv/bin/activate
   
   ```

3. **Instal seluruh dependensi:**

   ```
   pip install -r requirements.txt
   
   ```

4. **Jalankan aplikasi desktop overlay:**

   ```
   python app.py
   
   ```

## 👥 Pembagian Tugas Tim

| Anggota | Peran | Modul / File | Fokus Utama | 
| ----- | ----- | ----- | ----- | 
| **\[Nama Anggota A\]** | Data & Auto-Scheduler | `database.py`, `scheduler.py` | Skema data, CRUD, pemecah tugas otomatis, filter prioritas, & form input cepat | 
| **\[Nama Anggota B\]** | Time Tracker & Estimation Coach | `pomodoro.py`, `estimator.py` | Timer Pomodoro, pencatatan waktu aktual, kalkulasi koefisien meleset, & UI fokus | 
| **\[Danish Irham Aulia - 2606859042\]** | Group Mode, Laporan & UI Utama | `group_report.py`, `app.py`, `ui/` | Papan kontribusi kelompok, laporan mingguan, grafik analitik, integrasi PyWebView overlay, & dokumentasi | 

### Detail Tanggung Jawab

#### 1. Anggota A — *Data & Auto-Scheduler* (`database.py`, `scheduler.py`)

* Merancang skema penyimpanan data (SQLite/JSON) untuk tugas, subtugas, dan kategori.

* Membuat fitur CRUD tugas dengan kategori mata kuliah & jenis tugas kuliah.

* Membangun algoritma **Pemecah Tugas** & pembagian **Deadline Antara Otomatis** (`datetime`).

* Membuat logika filter **"3 Prioritas Hari Ini"**.

* Mendesain form input tugas cepat pada antarmuka overlay.

#### 2. Anggota B — *Time Tracker & Estimation Coach* (`pomodoro.py`, `estimator.py`)

* Membangun fitur **Timer Pomodoro** (sesi fokus 20–45 menit + jeda istirahat).

* Membuat sistem pencatat waktu aktual pengerjaan tugas ke database.

* Menulis algoritma **Estimation Coach** untuk menghitung *koefisien meleset* tiap jenis tugas.

* Menghubungkan rekomendasi estimasi realistis ke form input tugas.

* Mendesain antarmuka widget fokus & indikator estimasi vs aktual pada UI overlay.

3. #### Danish Irham Aulia — *Group Mode, Laporan & UI Utama* (`group_report.py`, `app.py`, `ui/`)

* Membangun **Papan Kontribusi Kelompok** (pembagian PIC, status, persentase kontribusi).

* Membuat generator **Laporan Mingguan Otomatis** (tugas selesai, jam fokus, akurasi estimasi).

* Membuat visualisasi grafik analitik menggunakan Chart.js / Plotly.

* Mengintegrasikan seluruh modul Python ke antarmuka utama **PyWebView** (pengaturan jendela *always-on-top*, *frameless* overlay, & komunikasi `pywebview.api`).

* Menyusun dokumentasi `README.md` dan `requirements.txt` di GitHub.