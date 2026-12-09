class LineCounter:
    """Count stable transitions across a horizontal line."""
    def __init__(self, margin=8, max_age=60):
        self.margin = margin
        self.max_age = max_age
        self.tracks = {}
        self.up = 0
        self.down = 0

    def update(self, detections, line, frame_index):
        for ident, center_y in detections:
            previous, seen = self.tracks.get(ident, (0, frame_index))
            if frame_index - seen > self.max_age:
                previous = 0
            side = 1 if center_y > line+self.margin else -1 if center_y < line-self.margin else 0
            if side and previous and side != previous:
                self.down += int(side == 1)
                self.up += int(side == -1)
            self.tracks[ident] = (side or previous, frame_index)
        self.tracks = {i:v for i,v in self.tracks.items() if frame_index-v[1] <= self.max_age}
        return self.up, self.down
