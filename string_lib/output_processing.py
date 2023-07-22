import cv2
import numpy as np

def get_order_image(nails, order, width, height, order_image, last_order_id):
    image = np.ones((width, height, 3), np.uint8) * 255 if order_image is None else order_image

    for i in range(last_order_id, len(order)-2):
        order1 = order[i]
        order2 = order[i+1]

        nail1 = nails[order1]
        nail2 = nails[order2]

        cv2.line(image, nail1, nail2, color=(0,0,0))
    return image

def show_order_image(nails, order, width, height):
    image = get_order_image(nails, order, width, height)
    
    cv2.imshow("image", image)
    cv2.waitKey()

def save_order_image(filename, nails, order, width, height, order_image=None, last_order_id=None):
    image = get_order_image(nails, order, width, height, order_image, last_order_id)
    for nail in nails:
        cv2.circle(image, nail, 10, (0,0,255))
    cv2.imwrite(filename, image)
