import cv2
import numpy as np

def get_contours(image, threshold_min, threshold_max):
    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    ret, thresh = cv2.threshold(grey, threshold_min, threshold_max, 0)
    cnts, hierarchy = cv2.findContours(thresh, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    w, h, c = image.shape
    contours = np.ones((w, h, 3), np.uint8) * 255
    cv2.drawContours(contours, cnts, -1, (0, 0, 0), 1)

    return cv2.cvtColor(contours, cv2.COLOR_BGR2GRAY)

def load(filename, width, height, threshold_min, threshold_max):
    image = cv2.resize(cv2.imread(filename), (width, height))

    grey = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    return grey, image