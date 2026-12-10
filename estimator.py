estimate_history = []


class Estimator:
    def __init__(self, focus_minutes=25, buffer_percent=20):
        self.default_minutes = focus_minutes
        self.buffer_percent = buffer_percent
        self.last_estimate = focus_minutes

    def calculate_estimate(self, actual_minutes_list=None):
        if actual_minutes_list is None:
            actual_minutes_list = [
                item["actual_minutes"]
                for item in estimate_history
                if item["actual_minutes"] is not None
            ]

        if actual_minutes_list:
            avg_minutes = sum(actual_minutes_list) / len(actual_minutes_list)
        else:
            avg_minutes = self.default_minutes

        realistic_minutes = round(avg_minutes * (1 + self.buffer_percent / 100))
        self.last_estimate = max(1, realistic_minutes)
        return self.last_estimate

    def set_buffer(self, buffer_percent):
        self.buffer_percent = buffer_percent


def estimate_track(task_id, estimated_minutes, actual_minutes=None):
    data = {
        "task_id": task_id,
        "estimated_minutes": estimated_minutes, 
        "actual_minutes": actual_minutes,
    }
    estimate_history.append(data)
    return data