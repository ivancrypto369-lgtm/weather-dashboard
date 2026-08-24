# 🌤️ Weather Dashboard

A modern, interactive weather dashboard that fetches real-time weather data from the OpenWeatherMap API. Built with Flask and vanilla JavaScript, featuring current weather, 5-day forecasts, and location-based weather retrieval.

## Features

✨ **Real-Time Weather Data**
- Current temperature, humidity, wind speed
- Atmospheric pressure and visibility
- Weather description and conditions
- Sunrise and sunset times

📅 **5-Day Forecast**
- Hourly weather predictions
- Temperature trends
- Precipitation probability
- Weather icons and descriptions

📍 **Location Features**
- Search weather by city name
- Geolocation-based weather (with browser permission)
- Automatic weather updates

🎨 **Modern UI**
- Responsive design for all devices
- Beautiful gradient backgrounds
- Animated cards and transitions
- Weather-appropriate icons

## Tech Stack

**Backend:**
- Python 3.8+
- Flask 3.0.0
- Requests 2.31.0

**Frontend:**
- HTML5
- CSS3 (with animations)
- JavaScript (vanilla, no frameworks)

**API:**
- OpenWeatherMap API

## Setup & Installation

### Prerequisites
- Python 3.8 or higher
- OpenWeatherMap API key (free at https://openweathermap.org/api)

### Installation Steps

1. **Clone the repository:**
   ```bash
   git clone https://github.com/ivancrypto369-lgtm/weather-dashboard.git
   cd weather-dashboard
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and add your OpenWeatherMap API key:
   ```
   OPENWEATHER_API_KEY=your_api_key_here
   FLASK_ENV=development
   FLASK_DEBUG=True
   ```

5. **Run the application:**
   ```bash
   python app.py
   ```

6. **Open in browser:**
   Navigate to `http://localhost:5000`

## Getting an OpenWeatherMap API Key

1. Go to [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Navigate to "API keys" in your account settings
4. Copy your API key
5. Add it to your `.env` file

## API Endpoints

### Current Weather
**GET** `/api/weather?city=London`
```json
{
  "success": true,
  "city": "London",
  "country": "GB",
  "temperature": 15.5,
  "humidity": 72,
  "description": "partly cloudy",
  "wind_speed": 3.5,
  "pressure": 1013,
  "cloudiness": 40,
  "visibility": 10000,
  "sunrise": "07:15:32",
  "sunset": "20:45:12"
}
```

### Weather by Coordinates
**GET** `/api/weather/coordinates?lat=51.51&lon=-0.13`
```json
{
  "success": true,
  "city": "London",
  "country": "GB",
  "temperature": 15.5,
  "humidity": 72,
  "description": "partly cloudy",
  "wind_speed": 3.5,
  "pressure": 1013,
  "cloudiness": 40,
  "visibility": 10000
}
```

### 5-Day Forecast
**GET** `/api/forecast?city=London`
```json
{
  "success": true,
  "city": "London",
  "country": "GB",
  "forecast": [
    {
      "datetime": "2024-01-15 12:00:00",
      "temperature": 16.2,
      "humidity": 70,
      "description": "partly cloudy",
      "wind_speed": 3.2,
      "rain_probability": 20,
      "clouds": 35
    }
  ]
}
```

### Health Check
**GET** `/api/health`
```json
{
  "status": "ok",
  "message": "Weather Dashboard API is running"
}
```

## Project Structure

```
weather-dashboard/
├── app.py                 # Flask application & routes
├── weather_api.py         # Weather API wrapper
├── requirements.txt       # Python dependencies
├── .env.example          # Environment template
├── .gitignore            # Git configuration
├── README.md             # This file
└── templates/
    └── index.html        # Main dashboard page
└── static/
    ├── style.css         # Stylesheet
    └── script.js         # Frontend logic
```

## Features in Detail

### Current Weather Display
- Large temperature display with weather icon
- Weather description and conditions
- 6-card detail grid showing:
  - Humidity percentage
  - Wind speed (converted to km/h)
  - Atmospheric pressure
  - Cloud coverage
  - Visibility distance
  - "Feels like" temperature

### Forecast Display
- Shows 5-day forecast (1 entry per day)
- Each card displays:
  - Date and time
  - Weather icon
  - Temperature
  - Weather description
  - Precipitation probability

### User Interactions
- **Search by City:** Enter any city name
- **Use Current Location:** Click the 📍 button to use browser geolocation
- **Keyboard Support:** Press Enter to search
- **Error Handling:** User-friendly error messages

## Responsive Design

The dashboard is fully responsive:
- **Desktop:** Multi-column layouts
- **Tablet:** Adjusted grid layouts
- **Mobile:** Single column, optimized spacing

## Performance Optimizations

- Efficient API caching with client-side storage
- Optimized CSS animations
- Lazy loading of forecast data
- Minimal JavaScript bundle

## Browser Support

- Chrome/Chromium 90+
- Firefox 88+
- Safari 14+
- Edge 90+

## Troubleshooting

### "API Key Invalid" Error
- Verify your API key is correct
- Check the key is for the "Current Weather Data" API
- Ensure your OpenWeatherMap account is active

### "City Not Found" Error
- Try using the city's English name
- Include the country code (e.g., "London, GB")
- Check spelling

### Geolocation Not Working
- Ensure HTTPS is used (on deployment)
- Check browser permissions for location
- Geolocation only works on secure contexts

### Port 5000 Already in Use
```bash
# Change port in app.py or run:
python app.py --port 5001
```

## Future Enhancements

- [ ] Save favorite cities
- [ ] Weather alerts
- [ ] Air quality index
- [ ] Multiple forecast models
- [ ] Dark/Light theme toggle
- [ ] Weather history graphs
- [ ] Severe weather warnings
- [ ] Multi-language support

## Contributing

Contributions are welcome! Please feel free to submit pull requests.

## License

MIT License - See LICENSE file for details

## Support

For issues and questions, please open an issue on GitHub.

---

Made with ❤️ for weather enthusiasts
