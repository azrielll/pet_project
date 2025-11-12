from flask import Flask, jsonify, render_template, request, send_from_directory
import json
import random
import os

app = Flask(__name__)

# Load JSON data
with open('animals.json', 'r', encoding='utf-8') as f:
    animals = json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/random')
def random_facts():
    return render_template('random_facts.html')

@app.route('/random_animal')
def random_animal():
    animal_type = request.args.get('type')
    filtered_animals = [a for a in animals if not animal_type or a['type'] == animal_type]
    if not filtered_animals:
        return jsonify({'error':'Tidak ada hewan dengan tipe tersebut'}), 404
    animal = random.choice(filtered_animals)
    return jsonify(animal)

@app.route('/animal_types')
def animal_types():
    types = sorted(list(set(animal['type'] for animal in animals)))
    return jsonify(types)


@app.route('/animals')
def all_animals():
    """Return the full list of animals as JSON.

    Used by the client-side search to filter across all items, not just
    the random sample shown on the homepage.
    """
    return jsonify(animals)


@app.route('/images/<path:filename>')
def serve_image(filename):
    """Serve image files from the project-level images/ folder.

    The `animals.json` already contains image paths like "images/xxx.jpg".
    Browsers will request `/images/xxx.jpg` — this route serves those files.
    """
    images_dir = os.path.join(app.root_path, 'images')
    return send_from_directory(images_dir, filename)

if __name__ == '__main__':
    app.run(debug=True)
