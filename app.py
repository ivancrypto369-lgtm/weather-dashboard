from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from weather_api import WeatherAPI
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
CORS(app)

# Configure app
app.config['JSON_SORT_KEYS'] = False

@app.route('/')
def index():
    """Render main dashboard page"""
    return render_template('index.html')

@app.route('/api/weather', methods=['GET'])
def get_weather():
    """API endpoint to get current weather"""
    city = request.args.get('city', 'London')
    
    if not city:
        return jsonify({"error": "City name is required"}), 400
    
    weather = WeatherAPI.get_current_weather(city)
    return jsonify(weather)

@app.route('/api/forecast', methods=['GET'])
def get_forecast():
    """API endpoint to get 5-day forecast"""
    city = request.args.get('city', 'London')
    
    if not city:
        return jsonify({"error": "City name is required"}), 400
    
    forecast = WeatherAPI.get_forecast(city)
    return jsonify(forecast)

@app.route('/api/weather/coordinates', methods=['GET'])
def get_weather_by_coordinates():
    """API endpoint to get weather by coordinates"""
    lat = request.args.get('lat', type=float)
    lon = request.args.get('lon', type=float)
    
    if lat is None or lon is None:
        return jsonify({"error": "Latitude and longitude are required"}), 400
    
    weather = WeatherAPI.get_weather_by_coordinates(lat, lon)
    return jsonify(weather)

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({"status": "ok", "message": "Weather Dashboard API is running"})

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({"error": "Resource not found"}), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    return jsonify({"error": "Internal server error"}), 500

if __name__ == '__main__':
    debug = os.getenv('FLASK_DEBUG', 'False') == 'True'
    app.run(debug=debug, host='0.0.0.0', port=5000)
