class PomodoroSession:
    def _init_(self,focus_duration=25,break_duration=5):
            self.focus_duration = focus_duration
            self.break_duration = break_duration
            self.second_left = focus_duration*60
            self.still_working = False
            self.mode = "Focus"
            self.focus_duration = focus_duration
            self.break_duration = break_duration
    def start(self):
          self.still_working = True
    def reset(self):
          self.still_working = False
          if self.mode == "Focus":
                self.second_left = self.focus_duration*60
          else:
                self.second_left = self.break_duration*60
    def change_mode(self):
          self.still_working = False
          if self.mode == "Focus":
                self.mode = "Break"
                self.second_left = self.break_duration*60
          else:
                self.mode = "Focus"
                self.second_left = self.focus_duration*60
session_history = []

def session_track(task_id, actual_minutes, mode="Focus"):
        data = {"task_id":task_id, "actual_minutes":actual_minutes, "mode": mode}
        session_history.append(data)
        return data