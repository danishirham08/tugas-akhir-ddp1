from datetime import datetime, timedelta
from database import load_tasks, add_task


def buat_tugas_terjadwal(
    judul,
    mata_kuliah,
    jenis_tugas,
    mode,
    estimasi_menit,
    deadline_akhir_str,
    daftar_subtugas_input,
):
    """Membuat tugas baru dan otomatis membagi tanggal deadline antara secara merata untuk setiap subtugas."""
    daftar_tugas = load_tasks()

    # Buat ID tugas baru otomatis (contoh: T-003)
    nomor_urut = len(daftar_tugas) + 1
    task_id = f"T-{nomor_urut:03d}"

    # Hitung selisih hari dari hari ini sampai deadline akhir
    hari_ini = datetime.now().date()
    deadline_akhir = datetime.strptime(deadline_akhir_str, "%Y-%m-%d").date()
    total_hari = (deadline_akhir - hari_ini).days

    # Jika deadline sudah lewat atau hari ini juga, jadikan minimal 1 hari
    if total_hari < 1:
        total_hari = 1

    jumlah_sub = len(daftar_subtugas_input)
    subtugas_jadi = []

    for indeks, item in enumerate(daftar_subtugas_input, start=1):
        # Rumus pembagian jarak deadline merata (Ariely & Wertenbroch)
        jarak_hari = round((total_hari / jumlah_sub) * indeks)
        tanggal_antara = hari_ini + timedelta(days=jarak_hari)

        # Pastikan tanggal antara tidak melewati deadline akhir
        if tanggal_antara > deadline_akhir:
            tanggal_antara = deadline_akhir

        subtugas_jadi.append({
            "id": f"{task_id}-S{indeks}",
            "judul": item["judul"],
            "pic": item.get("pic", "Saya"),
            "deadline_antara": tanggal_antara.strftime("%Y-%m-%d"),
            "status": "To Do",
        })

    tugas_baru = {
        "id": task_id,
        "judul": judul,
        "mata_kuliah": mata_kuliah,
        "jenis_tugas": jenis_tugas,
        "mode": mode,
        "estimasi_menit": estimasi_menit,
        "aktual_menit": 0,
        "deadline_akhir": deadline_akhir_str,
        "subtugas": subtugas_jadi,
    }

    add_task(tugas_baru)
    return tugas_baru


def get_prioritas_hari_ini():
    """Mengambil maksimal 3 subtugas paling mendesak yang belum selesai ('Done')."""
    daftar_tugas = load_tasks()
    semua_subtugas_aktif = []

    for tugas in daftar_tugas:
        for sub in tugas["subtugas"]:
            if sub["status"] != "Done":
                semua_subtugas_aktif.append({
                    "task_id": tugas["id"],
                    "judul_tugas_utama": tugas["judul"],
                    "mata_kuliah": tugas["mata_kuliah"],
                    "subtask_id": sub["id"],
                    "judul_subtugas": sub["judul"],
                    "pic": sub["pic"],
                    "deadline_antara": sub["deadline_antara"],
                    "status": sub["status"],
                })

    # Urutkan dari deadline_antara yang paling dekat / paling awal
    semua_subtugas_aktif.sort(key=lambda x: x["deadline_antara"])

    # Kembalikan maksimal 3 prioritas teratas
    return semua_subtugas_aktif[:3]


# --- BAGIAN UJI COBA ---
if __name__ == "__main__":
    print("=== TES BUAT TUGAS + AUTO-DEADLINE ===")
    sub_contoh = [
        {"judul": "Bikin kerangka slide", "pic": "Saya"},
        {"judul": "Isi materi & grafik", "pic": "Saya"},
        {"judul": "Latihan presentasi", "pic": "Saya"},
    ]

    hasil = buat_tugas_terjadwal(
        judul="Presentasi Proyek Akhir",
        mata_kuliah="DDP 1",
        jenis_tugas="Presentasi",
        mode="Individu",
        estimasi_menit=90,
        deadline_akhir_str="2026-12-09",
        daftar_subtugas_input=sub_contoh,
    )

    print(f"Tugas dibuat: {hasil['judul']} (Deadline Akhir: {hasil['deadline_akhir']})")
    for s in hasil["subtugas"]:
        print(f"  -> {s['judul']} | PIC: {s['pic']} | Deadline Antara: {s['deadline_antara']}")

    print("\n=== TES 3 PRIORITAS HARI INI ===")
    for idx, p in enumerate(get_prioritas_hari_ini(), start=1):
        print(f"{idx}. [{p['mata_kuliah']}] {p['judul_subtugas']} (Batas: {p['deadline_antara']})")