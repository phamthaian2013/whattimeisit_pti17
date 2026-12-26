"""Logic đo thời gian độc lập với giao diện (dễ kiểm thử)."""
from time import monotonic
from math import ceil


def format_time(seconds, centiseconds=False):
    # Stopwatch làm tròn xuống; countdown làm tròn lên để không hiện 0 sớm.
    ticks = int(max(0, seconds) * 100) if centiseconds else ceil(max(0, seconds))
    total, fraction = divmod(ticks, 100) if centiseconds else (ticks, 0)
    hours, remainder = divmod(total, 3600)
    minutes, secs = divmod(remainder, 60)
    text = f'{hours:02d}:{minutes:02d}:{secs:02d}'
    return text + f'.{fraction:02d}' if centiseconds else text


class Stopwatch:
    def __init__(self, now=monotonic):
        self.now = now
        self.reset()

    @property
    def running(self):
        return self.started_at is not None

    def elapsed(self):
        return self.saved + (self.now() - self.started_at if self.running else 0)

    def start(self):
        if not self.running:
            self.started_at = self.now()

    def pause(self):
        if self.running:
            self.saved = self.elapsed()
            self.started_at = None

    def reset(self):
        self.started_at = None
        self.saved = 0.0
        self.laps = []

    def lap(self):
        if not self.running:
            return None
        total = self.elapsed()
        previous = self.laps[-1][1] if self.laps else 0
        record = (total - previous, total)
        self.laps.append(record)
        return record


class Countdown:
    def __init__(self, duration=600, now=monotonic):
        self.now = now
        self.configure(duration)

    @property
    def running(self):
        return self.deadline is not None

    def configure(self, seconds):
        self.duration = max(0, seconds)
        self.reset()

    def remaining(self):
        return max(0, self.deadline - self.now()) if self.running else self.saved

    def start(self):
        if self.running:
            return False
        if self.saved <= 0:
            self.saved = self.duration
        if self.saved <= 0:
            return False
        self.deadline = self.now() + self.saved
        self.finished = False
        return True

    def pause(self):
        if self.running:
            if self.check_finished():
                return
            self.saved = self.remaining()
            self.deadline = None

    def reset(self):
        self.saved = self.duration
        self.deadline = None
        self.finished = False

    def check_finished(self):
        if self.running and self.remaining() <= 0:
            self.saved = 0
            self.deadline = None
            self.finished = True
            return True
        return False
