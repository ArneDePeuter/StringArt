import numpy as np
from typing import List

class Nail:
    def __init__(self, x: float, y: float, max_connections: int) -> None:
        self.x = x
        self.y = y
        self.connections = 0
        self.max_connections = max_connections

    def done(self) -> bool:
        return self.connections >= self.max_connections

    def dist(self, other: "Nail") -> float:
        return np.sqrt((other.x - self.x)**2 + (other.y - self.x)**2)
    
def init_nails_circle(width: float, height: float, nail_amount: int, max_connections: int) -> List[Nail]:
    board_size = max(width, height)

    radius = board_size / 2
    middle = (radius-1, radius-1)
    angle_delta = (2 * np.pi) / nail_amount

    nails = []
    for i in range(nail_amount):
        angle = i * angle_delta
        nail = Nail(
            x = middle[0] + np.cos(angle) * radius,
            y = middle[1] + np.sin(angle) * radius,
            max_connections = max_connections
        )
        nails.append(nail)
    return nails