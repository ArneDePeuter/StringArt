from string_lib import NailImage, Thread, init_nails_circle, init_image_array

input_file = "input/obamaman.jpg"
resize = 2
nail_amount = 300
max_connections = 20
thread_length = float("inf")
thread_width = 0

def main():
    image_array = init_image_array(input_file, resize)
    nails = init_nails_circle(width=image_array.shape[0], height=image_array.shape[1], nail_amount=300, max_connections=max_connections)
    thread = Thread(length=thread_length, width=thread_width)
    nail_image = NailImage(image_array, thread, nails)
    nail_image.next_n(n=10000)
    nail_image.output("output/obamaman.jpg")

if __name__ == "__main__":
    main()