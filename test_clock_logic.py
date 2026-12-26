import unittest
from clock_logic import Stopwatch, Countdown, format_time


class FakeClock:
    def __init__(self):
        self.seconds = 100.0

    def __call__(self):
        return self.seconds

    def advance(self, seconds):
        self.seconds += seconds


class ClockTests(unittest.TestCase):
    def test_stopwatch_pause_resume_reset(self):
        now = FakeClock()
        sw = Stopwatch(now=now)
        sw.start()
        now.advance(3.25)
        sw.start()  # Start lần hai không reset thời gian.
        self.assertEqual(sw.elapsed(), 3.25)
        sw.pause()
        now.advance(10)
        self.assertEqual(sw.elapsed(), 3.25)
        sw.start()
        now.advance(2.5)
        self.assertEqual(sw.elapsed(), 5.75)
        sw.reset()
        self.assertEqual(sw.elapsed(), 0)
        self.assertFalse(sw.running)

    def test_laps(self):
        now = FakeClock()
        sw = Stopwatch(now=now)
        self.assertIsNone(sw.lap())
        sw.start()
        now.advance(2)
        self.assertEqual(sw.lap(), (2, 2))
        now.advance(3)
        self.assertEqual(sw.lap(), (3, 5))
        sw.pause()
        self.assertIsNone(sw.lap())
        sw.reset()
        self.assertEqual(sw.laps, [])

    def test_countdown_pause_resume_reset(self):
        now = FakeClock()
        cd = Countdown(10, now=now)
        self.assertTrue(cd.start())
        self.assertFalse(cd.start())
        now.advance(3.5)
        self.assertEqual(cd.remaining(), 6.5)
        cd.pause()
        now.advance(100)
        self.assertEqual(cd.remaining(), 6.5)
        cd.start()
        now.advance(6)
        self.assertEqual(cd.remaining(), .5)
        self.assertFalse(cd.check_finished())
        now.advance(.5)
        self.assertTrue(cd.check_finished())
        self.assertEqual(cd.remaining(), 0)
        self.assertFalse(cd.running)
        self.assertTrue(cd.finished)
        self.assertFalse(cd.check_finished())  # Chỉ thông báo một lần.
        cd.reset()
        self.assertEqual(cd.remaining(), 10)
        self.assertFalse(cd.finished)

    def test_countdown_restart_and_zero(self):
        now = FakeClock()
        cd = Countdown(1, now=now)
        cd.start()
        now.advance(5)
        cd.check_finished()
        self.assertTrue(cd.start())
        self.assertEqual(cd.remaining(), 1)
        cd.configure(0)
        self.assertFalse(cd.start())
        cd.configure(3600)
        self.assertEqual(cd.remaining(), 3600)

    def test_format_time(self):
        self.assertEqual(format_time(3661), '01:01:01')
        self.assertEqual(format_time(0.01), '00:00:01')
        self.assertEqual(format_time(0), '00:00:00')
        self.assertEqual(format_time(3661.25, True), '01:01:01.25')
        self.assertEqual(format_time(-1), '00:00:00')


if __name__ == '__main__':
    unittest.main()
