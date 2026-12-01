import json
import os

# Nama file JSON tempat menyimpan seluruh data tugas
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAMA_FILE = os.path.join(BASE_DIR, "data_tugas.json")


def load_tasks():
    """Membaca semua data tugas dari file JSON."""
    # Jika file belum ada, otomatis buat file baru berisi list kosong []
    if not os.path.exists(NAMA_FILE):
        save_tasks([])
        return []

    with open(NAMA_FILE, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            # Jika file kosong atau rusak, kembalikan list kosong agar tidak error
            return []


def save_tasks(daftar_tugas):
    """Menyimpan seluruh daftar tugas (list of dict) ke dalam file JSON."""
    with open(NAMA_FILE, "w", encoding="utf-8") as file:
        # indent=4 membuat tampilan isi file JSON rapi dan mudah dibaca manusia
        json.dump(daftar_tugas, file, indent=4, ensure_ascii=False)


def add_task(tugas_baru):
    """Menambahkan 1 tugas baru ke daftar dan menyimpannya ke JSON."""
    daftar_tugas = load_tasks()
    daftar_tugas.append(tugas_baru)
    save_tasks(daftar_tugas)


def update_subtask_status(task_id, subtask_id, status_baru):
    """Mengubah status subtugas ('To Do', 'In Progress', atau 'Done')."""
    daftar_tugas = load_tasks()

    for tugas in daftar_tugas:
        if tugas["id"] == task_id:
            for sub in tugas["subtugas"]:
                if sub["id"] == subtask_id:
                    sub["status"] = status_baru
                    save_tasks(daftar_tugas)
                    return True
    return False


def update_actual_time(task_id, tambahan_menit):
    """Menambah waktu pengerjaan aktual (dipakai oleh fitur Pomodoro Anggota B)."""
    daftar_tugas = load_tasks()

    for tugas in daftar_tugas:
        if tugas["id"] == task_id:
            tugas["aktual_menit"] += tambahan_menit
            save_tasks(daftar_tugas)
            return True
    return False


def delete_task(task_id):
    """Menghapus tugas berdasarkan ID tugas."""
    daftar_tugas = load_tasks()
    # Menyaring semua tugas KECUALI yang ID-nya ingin dihapus
    daftar_baru = [tugas for tugas in daftar_tugas if tugas["id"] != task_id]

    if len(daftar_baru) < len(daftar_tugas):
        save_tasks(daftar_baru)
        return True
    return False


# --- BAGIAN UJI COBA (TESTING) ---
# Kode di bawah ini hanya berjalan jika kamu menjalankan file database.py secara langsung
if __name__ == "__main__":
    print("=== MENGECEK DATA JSON ===")
    semua_tugas = load_tasks()
    print(f"Total tugas terbaca: {len(semua_tugas)}")

    for t in semua_tugas:
        print(f"- [{t['id']}] {t['judul']} (Deadline: {t['deadline_akhir']})")

    # Tes ubah status subtugas S-001 menjadi 'Done'
    berhasil = update_subtask_status("T-001", "S-001", "Done")
    if berhasil:
        print("\nBerhasil mengubah status S-001 menjadi Done! Cek file data_tugas.json kamu.")