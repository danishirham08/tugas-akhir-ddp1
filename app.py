from pathlib import Path
import webview

#Import modules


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
        # Nantinya diganti return scheduler.get_top_3_priorities()
        return [
            {"id": 1, "title": "Bab 2 Laporan Praktikum", "course": "Basis Data", "est": 45},
            {"id": 2, "title": "Wireframe UI Overlay", "course": "IMK", "est": 30},
            {"id": 3, "title": "Latihan Soal Kuis", "course": "Struktur Data", "est": 25},
        ]

    def save_pomodoro_session(self, task_id, actual_minutes):
        # Nantinya diganti database.update_actual_time(task_id, actual_minutes)
        print(f"[LOG] Tugas ID {task_id} selesai dikerjakan selama {actual_minutes} menit.")
        return {"status": "ok"}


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
        transparent=True,    
        resizable=False,
    )

    api.set_window(window)
    webview.start(debug=True)  # Ubah debug=True jika ingin klik kanan -> Inspect Element