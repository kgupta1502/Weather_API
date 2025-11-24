from flask import Flask, jsonify, request

app = Flask(__name__)

weather_data = {
    "Abu Dhabi": {"temperature": 35, "condition": "Sunny"},
    "Dubai": {"temperature": 34, "condition": "Partly Cloudy"},
    "Mumbai": {"temperature": 30, "condition": "Rainy"}
}

@app.route('/api/weather')
def get_weather():
    city = request.args.get('city')
    if city in weather_data:
        return jsonify({city: weather_data[city]})
    else:
        return jsonify({"error": "City not found"})

if __name__ == '__main__':
    app.run(debug=True, port=5001)