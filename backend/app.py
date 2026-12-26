from flask import Flask, jsonify
from flask_cors import CORS
from pathlib import Path
import json, random

app = Flask(__name__)
CORS(app)

def get_facts():
    with (Path(__file__).parent / 'facts.json').open(encoding='utf-8') as file:
        return json.load(file)['facts']

@app.get('/api/health')
def health(): return jsonify({'status': 'ok'})

@app.get('/api/facts')
def facts(): return jsonify(get_facts())

@app.get('/api/fact')
def fact(): return jsonify({'fact': random.choice(get_facts())})

if __name__ == '__main__': app.run(host='0.0.0.0', port=5000)
