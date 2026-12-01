import os
from flask import Flask

app = Flask(__name__)


@app.get("/")
def index():
    return f"<h1>{os.environ.get('SITE_NAME', 'QA flow test')}</h1><p>CMO Studio template flow test. Not a real template.</p>"
