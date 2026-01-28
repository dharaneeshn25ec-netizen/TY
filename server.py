from flask import Flask, render_template

app = Flask(__name__, template_folder='venv/flask', static_folder='venv/flask')

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
