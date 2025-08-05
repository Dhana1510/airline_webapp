from flask import Flask, render_template, request
import pandas as pd
import os

app = Flask(__name__)

# Load the data
DATA_PATH = os.path.join('data', 'airline_data.csv')
df = pd.read_csv(DATA_PATH)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/result', methods=['POST'])
def result():
    city = request.form['city']
    filtered = df[df['Origin'].str.lower() == city.lower()]
    return render_template('index.html', tables=[filtered.to_html()], city=city)

if __name__ == '__main__':
    app.run(debug=True)
