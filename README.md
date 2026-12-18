# String Art

Turns a photo into string art. Nails are placed in a circle around the image, and a greedy algorithm builds the thread path one nail at a time: from the current nail, it picks the line that covers the most of what is left of the image, removes that line, and repeats.

![Example output](output/obamaman.jpg)

## Usage

```bash
pip install -r requirements.txt
python main.py
```

The input image, number of nails, maximum connections per nail and thread length are set at the top of `main.py`.
