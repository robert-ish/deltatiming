import time
class Deltatime:
    def __init__(self):
        self._last_time = time.perf_counter()
        self._time_scale = 1.0

    def tick(self):
        """Call this once per frame to update the internal timer."""
        if not self._paused:
            self._last_time = time.perf_counter()

    def get_delta(self):
        """Returns the time since the last tick. Only valid after tick()."""
        return (time.perf_counter() - self._last_time) * self._time_scale

    def set_time_scale(self, value):
        """Changes the multiplier for get_delta(). This will change how fast the game goes if you use delta time everywhere."""
        self._time_scale = value

    def get_time_scale(self):
        """Gets the current multiplier for get_delta()"""
        return self._time_scale

    def get_framerate(self, use_time_scale: bool = False):
        """Returns current framerate based on delta."""
        delta = self.get_delta()
        if delta == 0:
            return 0
        if use_time_scale:
            return 1.0 / delta
        else:
            real_delta = (time.perf_counter() - self._last_time)
            if real_delta == 0:
                return 0
            return 1.0 / real_delta

__all__ = [
    "Deltatime"
]