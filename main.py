from app import create_app, teardown_app
from string_lib import Process

def test():
    name = "obamaman"
    extension = "jpg"
    file = f"./input/{name}.{extension}"
    output = f"./output_{name}/"
    #TODO nail placement make absolutee
    p = Process(filename=file,
                width=5000,
                height=5000,
                threshold_min=100,
                threshold_max=200,
                nail_amount=1200,
                min_distance=0,
                max_distance=1000000,
                nail_limit=10,
                line_threshold=255,
                outputfolder=output)
    
    while True:
        p.next(100)
        p.update_images()
        print(f"update {p.counter}")
        if p.done:
            print(f"done, did {p.counter} connections!")
            return

if __name__ == "__main__":
    test()

    # app = create_app()
    # app.run()
    # teardown_app()