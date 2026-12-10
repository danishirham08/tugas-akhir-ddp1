from pathlib import Path
import webview
import estimator

# Import modules
import database
import pomodoro
import scheduler

import media_player


class BridgeAPI:

    def __init__(self):
        self._window = None
        self._is_pinned = True
        self.pomodoro = pomodoro.PomodoroSession()
        self.estimator = estimator.Estimator(focus_minutes=25, buffer_percent=20)
        self._sync_estimate_history()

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
        estimator.estimate_track(new_task_id, estimasi_total, actual_minutes=0)
        
        return {"status": "ok", "task": tugas_baru}

    def delete_task(self, task_id):
        return database.delete_task(task_id)

    def save_pomodoro_session(self, task_id, actual_minutes):
        """Menyimpan waktu kerja aktual ke data_tugas.json & mencatat ke estimator."""
        target_task_id = str(task_id)

        for tugas in database.load_tasks():
            for sub in tugas.get("subtugas", []):
                if sub.get("id") == target_task_id:
                    target_task_id = tugas["id"]
                    break

        berhasil = database.update_actual_time(target_task_id, int(actual_minutes))
        if berhasil:
            for t in database.load_tasks():
                if t["id"] == target_task_id:
                    estimator.estimate_track(
                        target_task_id,
                        t.get("estimasi_menit", 25),
                        t.get("aktual_menit", 0),
                    )
                    break

        print(f"[LOG] Tugas {target_task_id} (+{actual_minutes} menit) -> Tersimpan: {berhasil}")
        return {"status": "ok" if berhasil else "not_found"}

    def get_now_playing(self):
        return media_player.get_now_playing()

    def control_media(self, action):
        return media_player.control_media(action)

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

# =================== Pomodoro Timer =========================

    def _pomodoro_state(self, completed=False, finished_mode=None):
        return {
            "mode": self.pomodoro.mode,
            "second_left": self.pomodoro.second_left,
            "still_working": self.pomodoro.still_working,
            "focus_duration": self.pomodoro.focus_duration,
            "break_duration": self.pomodoro.break_duration,
            "completed": completed,
            "finished_mode": finished_mode,
        }

    def get_pomodoro_state(self):
        return self._pomodoro_state()

    def pomodoro_start(self):
        self.pomodoro.start()
        return self._pomodoro_state()

    def pomodoro_pause(self):
        self.pomodoro.pause()
        return self._pomodoro_state()

    def pomodoro_reset(self):
        self.pomodoro.reset()
        return self._pomodoro_state()

    def pomodoro_change_mode(self):
        self.pomodoro.change_mode()
        return self._pomodoro_state()

    def pomodoro_tick(self, task_id=None):
        sisa = self.pomodoro.tick()
        if sisa <= 0 and self.pomodoro.still_working:
            finished_mode = self.pomodoro.mode
            durasi = (
                self.pomodoro.focus_duration
                if finished_mode == "Focus"
                else self.pomodoro.break_duration
            )
            target_id = task_id or "GENERAL"

            # Catat ke riwayat sesi pomodoro.py
            pomodoro.session_track(target_id, durasi, finished_mode)

            # Jika sesi Focus selesai dan ada tugas terpilih, tambah aktual_menit di JSON
            if finished_mode == "Focus" and task_id:
                self.save_pomodoro_session(task_id, durasi)

            # Otomatis pindah mode (Focus -> Break atau Break -> Focus)
            self.pomodoro.change_mode()
            return self._pomodoro_state(completed=True, finished_mode=finished_mode)

        return self._pomodoro_state()

    # =================== Estimator =========================
    def _sync_estimate_history(self):
        """Memuat ulang riwayat aktual tugas dari JSON ke estimator saat aplikasi dibuka."""
        estimator.estimate_history.clear()
        for t in database.load_tasks():
            aktual = t.get("aktual_menit", 0)
            if aktual and aktual > 0:
                estimator.estimate_track(
                    t["id"],
                    t.get("estimasi_menit", 25),
                    aktual,
                )

    def get_realistic_estimate(self, matkul="", base_minutes=None):
        """Menghitung saran estimasi realistis (+buffer) dari histori atau input awal."""
        semua_tugas = database.load_tasks()
        matkul_clean = (matkul or "").strip().lower()

        # Prioritaskan histori dari mata kuliah yang sama jika ada
        actual_list = [
            t["aktual_menit"]
            for t in semua_tugas
            if t.get("aktual_menit", 0) > 0
            and matkul_clean
            and (t.get("matkul") or t.get("mata_kuliah") or "").strip().lower() == matkul_clean
        ]

        # Jika belum ada histori matkul tersebut, ambil dari seluruh tugas yang pernah dikerjakan
        if not actual_list:
            actual_list = [
                t["aktual_menit"]
                for t in semua_tugas
                if t.get("aktual_menit", 0) > 0
            ]

        if actual_list:
            saran = self.estimator.calculate_estimate(actual_list)
            return {
                "minutes": saran,
                "source": "history",
                "count": len(actual_list),
                "buffer": self.estimator.buffer_percent,
            }

        # Jika belum ada histori pengerjaan sama sekali, hitung buffer dari angka input saat ini
        dasar = int(base_minutes) if base_minutes and int(base_minutes) > 0 else 25
        temp_est = estimator.Estimator(
            focus_minutes=dasar,
            buffer_percent=self.estimator.buffer_percent,
        )
        saran = temp_est.calculate_estimate([])
        return {
            "minutes": saran,
            "source": "buffer",
            "count": 0,
            "buffer": self.estimator.buffer_percent,
        }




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