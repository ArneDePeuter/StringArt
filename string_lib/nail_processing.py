import math
import cv2
import numpy as np
import copy

def add_circle_nails(nails, nail_amount, width, height):
    board_size = max(width, height)

    radius = board_size / 2
    middle = (radius-1, radius-1)
    angle_delta = (2 * math.pi) / nail_amount

    for i in range(nail_amount):
        angle = i * angle_delta
        x = middle[0] + math.cos(angle) * radius
        y = middle[1] + math.sin(angle) * radius
        nails.append([math.floor(x), math.floor(y)])
    return nails

def add_countour_nails(nail_amount, image, threshold_min, threshold_max):
    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(grey, threshold_min, threshold_max, 0)
    cnts, _ = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    total_perimeter = 0
    for contour in cnts:
        perimeter = cv2.arcLength(contour, closed=True)
        total_perimeter += perimeter
    
    requested_nail_amount = nail_amount
    nails = []
    while True:
        for contour in cnts:
            perimeter = cv2.arcLength(contour, closed=True)

            num_nails_per_contour = int(nail_amount * (perimeter / total_perimeter))
            if num_nails_per_contour < 1:
                continue

            num_points = len(contour)
            step_size = max(num_points // num_nails_per_contour, 1)

            for i in range(0, num_points, step_size):
                x_nail, y_nail = contour[i][0]
                nails.append([x_nail, y_nail])
        
        if len(nails) >= requested_nail_amount:
            return nails[0:len(nails)-1]
        else:
            nails = []
            nail_amount += 1

def crop_circle(image):
    w, h, c = image.shape

    mask = np.zeros((h, w, 3), dtype=np.uint8)
    cv2.circle(mask, (w//2, h//2), w//2, (255,255,255), -1)

    circle_cropped = cv2.bitwise_and(image, mask)
    return circle_cropped

def init_nails(image, threshold_min, threshold_max, nail_amount):
    w, h, c = image.shape

    nails = add_countour_nails(nail_amount, crop_circle(copy.deepcopy(image)), threshold_min, threshold_max)

    return nails

def create_nail_img(filename, nails, width, height):
    image = np.ones((width, height, 3), np.uint8) * 255
    
    for nail in nails:
        cv2.circle(image, nail, 10, (0,0,255))

    cv2.imwrite(filename, image)