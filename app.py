from flask import Flask, render_template, request, redirect, url_for
from game_of_life import GameOfLife

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'


@app.route('/')
def index():
    GameOfLife(25, 25)
    return render_template('index.html')


@app.route('/live', methods=['GET', 'POST'])
def live():
    life = GameOfLife()
    
    life.form_new_generation()
    
    return render_template('live.html', life=life)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)