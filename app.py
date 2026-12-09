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

#    =================== Integrasi Database =========================
    def get_priorities(self):
        """Mengambil daftar tugas dari data_tugas.json."""
        return database.load_tasks()

    def add_new_task(self, payload):
  
        daftar_tugas = database.load_tasks()

        # Cari nomor ID tugas terakhir agar tidak bentrok meski ada tugas yang dihapus
        max_t = 0
        max_s = 0
        for t in daftar_tugas:
            try:
                num_t = int(str(t.get("id", "T-0")).split("-")[1])
                if num_t > max_t:
                    max_t = num_t
            except (IndexError, ValueError):
                pass

            for sub in t.get("subtugas", []):
                try:
                    num_s = int(str(sub.get("id", "S-0")).split("-")[1])
                    if num_s > max_s:
                        max_s = num_s
                except (IndexError, ValueError):
                    pass

        new_task_id = f"T-{max_t + 1:03d}"

        # Susun daftar subtugas sesuai skema database.py
        subtugas_list = []
        total_est_sub = 0
        for idx, sub in enumerate(payload.get("subtugas", []), start=1):
            est_sub = int(sub.get("estimasi_menit") or 30)
            total_est_sub += est_sub
            subtugas_list.append({
                "id": f"S-{max_s + idx:03d}",
                "judul": sub.get("judul", "").strip(),
                "estimasi_menit": est_sub,
                "status": "To Do",
            })

        estimasi_total = total_est_sub if subtugas_list else int(payload.get("estimasi_menit") or 60)

        tugas_baru = {
            "id": new_task_id,
            "judul": payload.get("judul", "").strip(),
            "matkul": payload.get("matkul", "").strip() or "Umum",
            "deadline_akhir": payload.get("deadline_akhir", ""),
            "estimasi_menit": estimasi_total,
            "aktual_menit": 0,
            "subtugas": subtugas_list,
        }

        database.add_task(tugas_baru)
        return {"status": "ok", "task": tugas_baru}

    def delete_task(self, task_id):
        return database.delete_task(task_id)

    def save_pomodoro_session(self, task_id, actual_minutes):
        ok = database.update_actual_time(task_id, actual_minutes)
        return {"status": "ok" if ok else "not_found"}

    def get_now_playing(self):
        return media_player.get_now_playing()

    def control_media(self, action):
        return media_player.control_media(action)

    def save_pomodoro_session(self, task_id, actual_minutes):
        """Menyimpan waktu kerja aktual ke data_tugas.json saat sesi Pomodoro selesai."""
        target_task_id = str(task_id)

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

    # =================== media player =========================

    def get_now_playing(self):
        return media_player.get_now_playing()

    def control_media(self, action):
        return media_player.control_media(action)

    # =================== compact mode ========================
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