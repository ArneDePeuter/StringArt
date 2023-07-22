from .image_processing import load
from .nail_processing import init_nails
from .string_processing import get_best_next_nail, remove_line, remove_order

import random
import cv2
import numpy as np

def get_nail_order(image, order, nails, string_amount, min_distance, max_distance):
    curr_nail = nails[order[-1]]

    for _ in range(string_amount):
        next_nail = get_best_next_nail(image, curr_nail, nails, min_distance, max_distance)
        if next_nail is None:
            return
        
        remove_line(curr_nail, next_nail, image)
        order.append(nails.index(next_nail))

        curr_nail = next_nail   

def apply_contours_diff_as_white(gray_image, contours_before, contours_after):
    canvas = np.zeros_like(gray_image)
    cv2.drawContours(canvas, contours_after, -1, 255, thickness=cv2.FILLED)
    cv2.drawContours(canvas, contours_before, -1, 0, thickness=cv2.FILLED)
    diff_image = cv2.bitwise_not(canvas)
    result_image = cv2.bitwise_or(gray_image, diff_image)
    return result_image

def process(filename, width, height, nail_amount, contour_string_amount, noise_string_amount, min_distance, max_distance, threshold_min, threshold_max):
    processed_images = load(filename, width, height, threshold_min, threshold_max)

    gray = processed_images["gray"]
    contours = processed_images["contours"]

    nails = init_nails(nail_amount, width, height)

    order = [nails.index(random.choice(nails))]

    get_nail_order(contours, order, nails, contour_string_amount, min_distance, max_distance)
    remove_order(gray, order, nails)
    get_nail_order(gray, order, nails, noise_string_amount, min_distance, max_distance)

    return nails, order



