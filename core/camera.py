class Camera:
    def __init__(self, screen_w, screen_h):
        self.x = 0
        self.y = 0
        self.screen_w = screen_w
        self.screen_h = screen_h

    def update(self, dt, target, map_w, map_h):
        self.x = self._clamp(target.x + target.width // 2 - self.screen_w // 2, map_w, self.screen_w)
        self.y = self._clamp(target.y + target.height // 2 - self.screen_h // 2, map_h, self.screen_h)

    def _clamp(self, pos, map_size, screen_size):
        if map_size <= screen_size:
            return (map_size - screen_size) // 2
        return max(0, min(pos, map_size - screen_size))

    def apply(self, world_x, world_y):
        return round(world_x) - round(self.x), round(world_y) - round(self.y)