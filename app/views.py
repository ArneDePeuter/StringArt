from flask import Blueprint, render_template, request, redirect, url_for

from string_lib import Process
from threading import Thread
import math

from . import process

views = Blueprint('views', __name__)

def get_or_default(name, request, type, default):
    get = request.form.get(name)
    if get == "":
        return type(default)
    return type(get)

@views.route('/', methods=["GET", "POST"])
def home():
    global process

    if request.method == "POST":
        button = request.form.get('submit_button')
        if button == "init":
            width = request.form.get('width')
            if width == '':
                width
            process = Process(filename=get_or_default("filename", request, str, "./input/sqr.png"),
                              width=get_or_default("width", request, int, 5000),
                              height=get_or_default("height", request, int, 5000),
                              threshold_min=get_or_default("threshold min", request, int, 127),
                              threshold_max=get_or_default("threshold max", request, int, 255),
                              nail_amount=get_or_default("nail amount", request, int, 500),
                              min_distance=get_or_default("min distance", request, int, 0),
                              max_distance=get_or_default("max distance", request, float, math.inf),
                              outputfolder="./app/static/")
        return redirect(url_for('views.home'))
    return render_template("init.html")

@views.route('/run', methods=["GET", "POST"])
def run():
    global process

    if request.method == "POST":
        button = request.form.get('submit_button')
        if button == "next":
            process.next()   
            process.update_images()           
        return redirect(url_for('views.run'))
    
    return render_template("run.html", counter=0 if process is None else process.counter)
