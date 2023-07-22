import numpy as np
from skimage.draw import line
import math
import numpy as np
import math
from skimage.draw import line

def get_line(nail1, nail2):
    return line(nail1[1], nail1[0], nail2[1], nail2[0])

def remove_line(nail1, nail2, image_array):
    rr, cc = get_line(nail1, nail2)
    image_array[rr,cc] = 255

def get_line_intensity(image_array, start_point, end_point):
    rr, cc = get_line(start_point, end_point)
    line_values = image_array[rr, cc]

    white_pixel_count = (line_values > 127).sum()
    white_ness = white_pixel_count / line_values.size

    line_intensity = np.mean(line_values)
    return line_intensity * white_ness

def get_best_next_nail(image_array, curr_nail, nails, min_distance, max_distance, nailcrowding, nail_limit, line_threshold):
    best_nail = None
    best_intensity = float('inf')

    for target_nail in nails:
        if target_nail == curr_nail: 
            continue

        distance = np.linalg.norm(np.array(target_nail) - np.array(curr_nail))
        if distance < min_distance or distance > max_distance:
            continue

        if nailcrowding[str(target_nail)] >= nail_limit:
            continue
        
        line_intensity = get_line_intensity(image_array, curr_nail, target_nail)

        if line_intensity > line_threshold:
            continue

        if line_intensity <= best_intensity:
            best_intensity = line_intensity
            best_nail = target_nail


        
    return best_nail

def remove_order(image, order, nails):
    for i, order1 in enumerate(order[:len(order)-2]):
        order2 = order[i+1]

        nail1 = nails[order1]
        nail2 = nails[order2]

        remove_line(nail1, nail2, image)