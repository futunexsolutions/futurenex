from flask import *
from databse import *
public=Blueprint("public",__name__)

@public.route('/')
def home():
    return render_template('index.html')