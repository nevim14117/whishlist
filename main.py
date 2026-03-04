from flask import Flask, render_template
import json
import os

app = Flask(__name__)

@app.route('/')
def home():
    """Render the homepage with wishlist items loaded from JSON file."""
    # read JSON file located next to main.py
    json_path = os.path.join(os.path.dirname(__file__), 'wishlist.json')
    try:
        with open(json_path, 'r', encoding='utf-8') as f:
            items = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        items = []
    return render_template('home.html', items=items)

if __name__ == '__main__':
    app.run(debug=True)