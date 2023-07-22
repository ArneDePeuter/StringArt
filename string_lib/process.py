from .image_processing import load
from .nail_processing import init_nails, create_nail_img
from .string_processing import get_best_next_nail, remove_line
from .output_processing import save_order_image

import cv2
import numpy as np
import random

class Process:
    def __init__(self, filename, width, height, threshold_min, threshold_max, nail_amount, min_distance, max_distance, outputfolder, nail_limit, line_threshold) -> None:
        self.outputfolder = outputfolder

        self.process_image, self.input_image = load(filename, width, height, threshold_min, threshold_max)

        self.output_image = np.ones((width, height, 3), np.uint8) * 255
        
        self.last_order_id = 0

        self.init_images()

        self.nails = init_nails(self.input_image, threshold_min, threshold_max, nail_amount)  
        print(len(self.nails))  
        create_nail_img(outputfolder+"nailimg.jpg", self.nails, width, height)
        
        self.order = [random.randint(0, len(self.nails)-1)]

        self.width = width
        self.height = height

        self.min_distance = min_distance
        self.max_distance = max_distance
        
        self.counter = 0

        self.running = False
        self.done = False

        self.nail_limit = nail_limit
        self.nailcrowding = {}
        for nail in self.nails:
            self.nailcrowding[str(nail)] = 0

        self.line_threshold = line_threshold

    def update(self):
        prev_nail = self.nails[self.order[-1]]
        next_nail = get_best_next_nail(self.process_image, prev_nail, self.nails, self.min_distance, self.max_distance, self.nailcrowding, self.nail_limit, self.line_threshold)

        if next_nail is None:
            self.done = True
            return
        
        self.nailcrowding[str(next_nail)] += 1

        remove_line(prev_nail, next_nail, self.process_image)
        self.order.append(self.nails.index(next_nail))
            
    def next(self, amount=100):
        if self.done:
            return
        
        for i in range(amount):
            if self.done:
                self.counter += i
                return
            self.update()
        self.counter += amount

    def start(self):
        if self.done:
            return
        
        self.running = True

        while self.running and not self.done:
            self.update()
            self.counter += 1

        self.stop()
            
    def stop(self):
        self.running = False

    def init_images(self):
        cv2.imwrite(self.outputfolder+"input.jpg", self.input_image)
        cv2.imwrite(self.outputfolder+"process_image_start.jpg", self.process_image)
        
    def update_images(self):
        save_order_image(filename=self.outputfolder+"output.jpg", 
                         nails=self.nails, 
                         order=self.order, 
                         width=self.width, 
                         height=self.height,
                         order_image=self.output_image,
                         last_order_id=self.last_order_id)
        self.last_order_id = len(self.order)
        cv2.imwrite(self.outputfolder+"process_image.jpg", self.process_image)
