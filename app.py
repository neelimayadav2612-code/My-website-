from flask import Flask
app = Flask(__name__)

@app.route('/')
def home():
    return "<h1>Namaste! Naa website live ayindhi</h1><p>Made by Neelima</p>"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
