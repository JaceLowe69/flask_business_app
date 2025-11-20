from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/')
def contact():
    return render_template('contact.html')

@app.route('/')
def services():
    return render_template('services.html')

@app.route('/')
def about():
    return render_template('about.html')


if __name__== '__main__':
    app.run(debug=True)