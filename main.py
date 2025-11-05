from flask import *
from public import public
app = Flask(__name__)

app.secret_key='secret_key'
app.register_blueprint(public)

if __name__ == '__main__':
    app.run(debug=True,port=5001)
