from typing import Iterable
import numpy as np
from skimage.draw import line
from PIL import Image
from tqdm import tqdm

from random import choice
from .thread import Thread
from .nail import Nail

class NailImage:
    def __init__(self, image_array: np.ndarray, thread: Thread, nails: Iterable[Nail]) -> None:
        self.image_array = image_array
        self.thread = thread
        self.nails = nails
        self.nail_order: list[Nail] = [choice(nails)]

    def get_next_nail(self) -> Nail|None:
        curr_nail = self.nail_order[-1]

        best_nail = None
        best_line_score: float = 0
        for nail in self.nails:
            # cant accept more threads
            if nail.done():
                continue

            # cant draw thread to same nail
            if nail == curr_nail:
                continue

            # the thread is too short
            if nail.dist(curr_nail) > self.thread.length:
                continue

            # check for better line
            line_score = self.get_line_score(curr_nail, nail)
            if line_score > best_line_score:
                best_nail = nail
                best_line_score = line_score
        
        return best_nail
    
    @staticmethod
    def get_line(nail1: Nail, nail2: Nail) -> np.ndarray[int]:
        return line(
            np.floor(nail1.x).astype(int),
            np.floor(nail1.y).astype(int),
            np.floor(nail2.x).astype(int),
            np.floor(nail2.y).astype(int)
        )

    def get_line_score(self, nail1: Nail, nail2: Nail) -> float:
        rr, cc = self.get_line(nail1, nail2)
        line_values = self.image_array[rr, cc]

        white_pixel_count = (line_values > 127).sum()
        white_ness = white_pixel_count / line_values.size

        line_intensity = np.mean(line_values)
        return line_intensity * white_ness

    def remove_line(self, nail1, nail2) -> None:
        rr, cc = self.get_line(nail1, nail2)
        self.image_array[rr,cc] = 0
        self.thread.length -= nail1.dist(nail2)
    
    def next(self) -> bool:
        next_nail = self.get_next_nail()
        if next_nail is None:
            return False
        
        curr_nail = self.nail_order[-1]
        self.nail_order.append(next_nail)
        self.remove_line(curr_nail, next_nail)
        curr_nail.connections += 1
        return True

    def next_n(self, n: int = 100) -> None:
        for _ in tqdm(range(n)):
            if not self.next():
                break

    def output(self, filename: str) -> None:
        img = np.ones((self.image_array.shape[0], self.image_array.shape[1])) * 255
        for i in range(len(self.nail_order) - 2):
            rr, cc = self.get_line(self.nail_order[i], self.nail_order[i+1])
            img[rr, cc] = 0
        Image.fromarray(img).convert("L").save(filename)