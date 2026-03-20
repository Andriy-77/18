from flask import Flask, jsonify
import requests
import random

app = Flask(__name__)

@app.route('/breeds-dogs', methods=['GET'])
def get_random_breed():
    response = requests.get('https://dogapi.dog/api/v2/breeds')
    data = response.json()

    breeds = data.get('data', [])

    if not breeds:
        return jsonify({'error': 'No breeds found'}), 404

    random_breed = random.choice(breeds)

    breed_name = random_breed['attributes']['name']
    breed_description = random_breed['attributes']['description']

    return jsonify({
        'breed': breed_name,
        'description': breed_description
    })

if __name__ == '__main__':
    app.run(debug=True)