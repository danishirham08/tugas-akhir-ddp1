from pathlib import Path
import webview

# Import modules
import database
import scheduler

import media_player


class BridgeAPI:

    def __init__(self):
        self._window = None
        self._is_pinned = True

    def set_window(self, window):
        self._window = window

    def close_app(self):
        if self._window:
            self._window.destroy()

    def toggle_pin(self):
        if self._window:
            self._is_pinned = not self._is_pinned
            self._window.on_top = self._is_pinned
            return self._is_pinned

    def get_priorities(self):
        """Mengambil maksimal 3 subtugas prioritas hari ini dari scheduler.py."""
        prioritas_asli = scheduler.get_prioritas_hari_ini()
        semua_tugas = database.load_tasks()

        # Ambil estimasi waktu dari tugas induknya
        peta_estimasi = {t["id"]: t["estimasi_menit"] for t in semua_tugas}

        hasil_ui = []
        for item in prioritas_asli:
            hasil_ui.append({
                "id": item["subtask_id"],
                "task_id": item["task_id"],
                "title": item["judul_subtugas"],
                "course": item["mata_kuliah"],
                "deadline": item["deadline_antara"],
                "est": peta_estimasi.get(item["task_id"], 25),
            })
        return hasil_ui

    def save_pomodoro_session(self, task_id, actual_minutes):
        """Menyimpan waktu kerja aktual ke data_tugas.json saat sesi Pomodoro selesai."""
        target_task_id = str(task_id)

        # Jika UI mengirimkan ID subtugas (misal 'S-001'), cari ID tugas induknya ('T-001')
        for tugas in database.load_tasks():
            for sub in tugas["subtugas"]:
                if sub["id"] == target_task_id:
                    target_task_id = tugas["id"]
                    break

        berhasil = database.update_actual_time(target_task_id, int(actual_minutes))
        print(f"[LOG] Tugas {target_task_id} (+{actual_minutes} menit) -> Tersimpan: {berhasil}")
        return {"status": "ok" if berhasil else "not_found"}


    def get_all_tasks(self):
        """Mengambil seluruh daftar tugas dari data_tugas.json."""
        return database.load_tasks()

    def complete_subtask(self, task_id, subtask_id):
        """Menandai subtugas selesai ('Done') saat dicentang di UI."""
        berhasil = database.update_subtask_status(task_id, subtask_id, "Done")
        return {"status": "ok" if berhasil else "not_found"}

    def create_task(self, judul, mata_kuliah, jenis_tugas, mode, estimasi_menit, deadline_akhir, daftar_subtugas):
        """Membuat tugas baru beserta pembagian deadline subtugas otomatis."""
        tugas_baru = scheduler.buat_tugas_terjadwal(
            judul=judul,
            mata_kuliah=mata_kuliah,
            jenis_tugas=jenis_tugas,
            mode=mode,
            estimasi_menit=int(estimasi_menit),
            deadline_akhir_str=deadline_akhir,
            daftar_subtugas_input=daftar_subtugas,
        )
        return {"status": "ok", "task": tugas_baru}

    # media player

    def get_now_playing(self):
        return media_player.get_now_playing()

    def control_media(self, action):
        return media_player.control_media(action)

    def set_compact_mode(self, is_compact):
        if self._window:
            if is_compact:
               
                self._window.resize(350, 92)
                
            else:
         
                self._window.resize(350, 520)


if __name__ == "__main__":
    api = BridgeAPI()
    html_file = Path(__file__).parent / "ui" / "index.html"

    window = webview.create_window(
        title="Study Overlay",
        url=str(html_file),
        js_api=api,
        width=350,
        height=520,
        x=1000,
        y=80,
        frameless=True,
        on_top=True,
        transparent=False,
        background_color="#14141b",
        resizable=False,
    )

    api.set_window(window)
    webview.start(debug=False)