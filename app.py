from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# # Настройка базы данных
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite://blog.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# # создали базу данных
# db = SQLAlchemy(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/create')
def create():
    return render_template('create.html')


@app.route('/delete')
def delete(id):
    pass


if __name__ == "__main__":
    app.run(debug=True)