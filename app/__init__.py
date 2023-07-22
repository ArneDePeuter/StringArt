from flask import Flask
import threading

from string_lib import Process

process: Process = None

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = "hfasjklowrjewlqrrjalkvjocioasjdlk"

    from .views import views

    app.register_blueprint(views, url_prefix="/")
    return app

def teardown_app():
    if process is not None:
        if process.running:
            process.stop()
            threads = threading.enumerate()
            for thread in threads:
                thread.join()