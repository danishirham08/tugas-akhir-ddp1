# KERJAIN⚡

Aplikasi manajemen tugas kuliah berbasis **PyWebView** (*desktop overlay* yang dapat melayang di atas jendela aplikasi lain / *always-on-top*) untuk membantu mahasiswa memecah tugas besar menjadi subtugas terjadwal, menjaga fokus dengan teknik Pomodoro, serta melatih akurasi estimasi waktu pengerjaan.

---

## Fitur Utama

* **Desktop Overlay Widget:** Jendela aplikasi ringan tanpa bingkai (*frameless*), serta mudah digeser di layar kerja.
* **Media Control:** Fitur mengontrol media yang diputar di background.
* **Manajemen Tugas dan Auto-Scheduler:** Pengelolaan tugas (CRUD) berdasarkan mata kuliah dan jenis tugas, pemecah tugas otomatis lengkap dengan pembagian *deadline* antara, serta filter **"3 Prioritas Hari Ini"**.
* **Timer Pomodoro dan Time Tracker:** Pengatur sesi fokus (20-45 menit) dan jeda istirahat yang otomatis mencatat durasi pengerjaan aktual ke database.
* **Estimation Coach:** Menganalisis riwayat pengerjaan untuk menghitung *koefisien meleset* tiap jenis tugas dan memberikan rekomendasi estimasi waktu yang lebih realistis saat membuat tugas baru.

---

## Teknologi yang Digunakan

* **Bahasa Pemrograman:** Python 3.9+
* **Desktop Wrapper / GUI:** PyWebView (`pywebview`)
* **Antarmuka (Frontend):** HTML5, CSS3, JavaScript
* **Penyimpanan Data:** SQLite / JSON
* **Manipulasi Waktu:** Python `datetime`
* **Media Player:** PIP `media.control`

---

## Struktur Proyek

```text
tugas-akhir-ddp1/
├── ui/
│   ├── index.html          # Struktur antarmuka (dashboard utama & form tambah tugas)
│   ├── style.css           # Styling tema dark charcoal-crimson & layout mode compact
│   └── script.js           # Logika interaksi UI, timer, media player, & komunikasi API
├── .gitignore              # Daftar file/folder yang diabaikan Git (__pycache__, venv, dll.)
├── app.py                  # Entry point aplikasi PyWebView & jembatan API Python-JS
├── data_tugas.json         # Penyimpanan lokal data tugas dan subtugas dalam format JSON
├── database.py             # Operasi CRUD untuk membaca dan menyimpan data_tugas.json
├── estimator.py            # Perhitungan estimasi durasi realistis (+buffer) berbasis histori
├── media_player.py         # Integrasi kontrol & metadata media Windows (SMTC)
├── pomodoro.py             # Manajemen sesi fokus, istirahat, dan pencatatan riwayat Pomodoro
├── README.md               # Dokumentasi proyek
├── requirements.txt        # Daftar dependensi package Python yang dibutuhkan
└── scheduler.py            # Penjadwalan otomatis dan pembagian deadline subtugas
```

---

## Cara Instalasi dan Menjalankan Aplikasi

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

4. **Jalankan aplikasi desktop overlay:**
   ```bash
   python app.py
   ```

---

## Pembagian Tugas Tim

| Nama dan NPM | Peran | Modul / File |
| :--- | :--- | :--- |
| Chandra Budiman - 2606748093 | Data | `scheduler.py`, `database.py`|
| Vyanoce N Sihaloho - 2606888585 | Time Tracker & Estimation Coach | `pomodoro.py`, `estimator.py` |
| Danish Irham Aulia - 2606859042 | Media Player, Compact Mode & UI Utama | `media_player.py`, `app.py`, `ui/` |

### Detail Tanggung Jawab

#### 1. Anggota A: Chandra Budiman (2606748093) — *Data & Auto-Scheduler*
* **Modul:** `database.py`, `scheduler.py`
* Merancang skema penyimpanan data (SQLite/JSON) untuk tugas, subtugas, dan kategori.
* Membuat fitur CRUD tugas dengan kategori mata kuliah dan jenis tugas kuliah.
* Membangun algoritma **Pemecah Tugas** dan pembagian **Deadline Antara Otomatis** (`datetime`).
* Membuat logika filter **"3 Prioritas Hari Ini"**.
* Mendesain form input tugas cepat pada antarmuka overlay.

#### 2. Anggota B: Vyanoce N Sihaloho (2606888585) — *Time Tracker & Estimation Coach*
* **Modul:** `pomodoro.py`, `estimator.py`
* Membangun fitur **Timer Pomodoro** (sesi fokus 20-45 menit + jeda istirahat).
* Membuat sistem pencatat waktu aktual pengerjaan tugas ke database.
* Menulis algoritma **Estimation Coach** untuk menghitung *koefisien meleset* tiap jenis tugas.
* Menghubungkan rekomendasi estimasi realistis ke form input tugas.
* Mendesain antarmuka halaman fokus dan indikator estimasi vs aktual.

#### 3. Anggota C: Danish Irham Aulia (2606859042) — *Media Player, Compact Mode, & UI Utama*
* **Modul:** `media_player.py`, `app.py`, `ui/`, `media_player.py`
* Membangun **Media Player** (Integrasi dengan windows media player).
* Membuat **Compact Mode** (Mode compact agar tidak menghalangi user)
* Mengintegrasikan seluruh modul Python dan tampilan HTML/CSS/JS ke jendela utama **PyWebView**.
* Menyusun dokumentasi `README.md` dan `requirements.txt` di GitHub.