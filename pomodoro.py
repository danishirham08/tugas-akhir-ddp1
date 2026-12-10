class PomodoroSession:
    def __init__(self, focus_duration=25, break_duration=5):
        self.focus_duration = focus_duration
        self.break_duration = break_duration
        self.second_left = focus_duration * 60
        self.still_working = False
        self.mode = "Focus"

    def start(self):
        self.still_working = True

    def pause(self):
        self.still_working = False

    def reset(self):
        self.still_working = False
        if self.mode == "Focus":
            self.second_left = self.focus_duration * 60
        else:
            self.second_left = self.break_duration * 60

    def change_mode(self):
        self.still_working = False
        if self.mode == "Focus":
            self.mode = "Break"
            self.second_left = self.break_duration * 60
        else:
            self.mode = "Focus"
            self.second_left = self.focus_duration * 60

    def tick(self):
        """Mengurangi 1 detik jika timer sedang berjalan."""
        if self.still_working and self.second_left > 0:
            self.second_left -= 1
        return self.second_left


session_history = []


def session_track(task_id, actual_minutes, mode="Focus"):
    data = {
        "task_id": task_id,
        "actual_minutes": actual_minutes,
        "mode": mode,
    }
    session_history.append(data)
    return data