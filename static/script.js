// DOM Elements
const cityInput = document.getElementById('cityInput');
const searchBtn = document.getElementById('searchBtn');
const locationBtn = document.getElementById('locationBtn');
const currentWeatherCard = document.getElementById('currentWeatherCard');
const forecastContainer = document.getElementById('forecastContainer');
const errorMessage = document.getElementById('errorMessage');

// API Functions
async function fetchWeather(city) {
    try {
        showLoading(currentWeatherCard);
        clearError();

        const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
        const data = await response.json();

        if (!data.success) {
            showError(data.error || 'Failed to fetch weather data');
            showLoading(currentWeatherCard);
            return;
        }

        displayCurrentWeather(data);
        fetchForecast(city);
    } catch (error) {
        showError('Error fetching weather: ' + error.message);
        showLoading(currentWeatherCard);
    }
}

async function fetchWeatherByCoordinates(lat, lon) {
    try {
        showLoading(currentWeatherCard);
        clearError();

        const response = await fetch(`/api/weather/coordinates?lat=${lat}&lon=${lon}`);
        const data = await response.json();

        if (!data.success) {
            showError(data.error || 'Failed to fetch weather data');
            showLoading(currentWeatherCard);
            return;
        }

        displayCurrentWeather(data);
        // Fetch forecast using the city name
        if (data.city) {
            fetchForecast(data.city);
        }
    } catch (error) {
        showError('Error fetching weather: ' + error.message);
        showLoading(currentWeatherCard);
    }
}

async function fetchForecast(city) {
    try {
        showLoading(forecastContainer);

        const response = await fetch(`/api/forecast?city=${encodeURIComponent(city)}`);
        const data = await response.json();

        if (!data.success) {
            forecastContainer.innerHTML = '<p>Failed to load forecast</p>';
            return;
        }

        displayForecast(data.forecast);
    } catch (error) {
        console.error('Error fetching forecast:', error);
        forecastContainer.innerHTML = '<p>Error loading forecast</p>';
    }
}

// Display Functions
function displayCurrentWeather(data) {
    const html = `
        <div class="city-name">${data.city}, ${data.country}</div>
        <div class="city-country">Current Weather</div>
        <div class="weather-icon">${getWeatherIcon(data.icon)}</div>
        <div class="temperature">${Math.round(data.temperature)}°C</div>
        <div class="description">${data.description}</div>
    `;

    currentWeatherCard.innerHTML = html;

    // Update details
    document.getElementById('humidity').textContent = `${data.humidity}%`;
    document.getElementById('windSpeed').textContent = `${Math.round(data.wind_speed * 3.6)} km/h`;
    document.getElementById('pressure').textContent = `${data.pressure} hPa`;
    document.getElementById('cloudiness').textContent = `${data.clouds}%`;
    document.getElementById('visibility').textContent = `${(data.visibility / 1000).toFixed(1)} km`;
    document.getElementById('feelsLike').textContent = `${Math.round(data.feels_like)}°C`;
    document.getElementById('sunrise').textContent = data.sunrise;
    document.getElementById('sunset').textContent = data.sunset;
}

function displayForecast(forecast) {
    // Filter to show one forecast per day (every 8th item, as API provides 3-hour intervals)
    const dailyForecast = forecast.filter((_, index) => index % 8 === 0).slice(0, 5);

    const html = dailyForecast.map(item => `
        <div class="forecast-card">
            <div class="forecast-datetime">${formatDateTime(item.datetime)}</div>
            <div class="forecast-icon">${getWeatherIcon(item.icon)}</div>
            <div class="forecast-temp">${Math.round(item.temperature)}°C</div>
            <div class="forecast-description">${item.description}</div>
            <div class="forecast-rain">💧 ${Math.round(item.rain_probability)}%</div>
        </div>
    `).join('');

    forecastContainer.innerHTML = html || '<p>No forecast available</p>';
}

// Utility Functions
function getWeatherIcon(iconCode) {
    const iconMap = {
        '01d': '☀️',
        '01n': '🌙',
        '02d': '⛅',
        '02n': '🌥️',
        '03d': '☁️',
        '03n': '☁️',
        '04d': '☁️',
        '04n': '☁️',
        '09d': '🌧️',
        '09n': '🌧️',
        '10d': '🌦️',
        '10n': '🌧️',
        '11d': '⛈️',
        '11n': '⛈️',
        '13d': '❄️',
        '13n': '❄️',
        '50d': '🌫️',
        '50n': '🌫️',
    };
    return iconMap[iconCode] || '🌤️';
}

function formatDateTime(dateTimeStr) {
    const date = new Date(dateTimeStr);
    const day = date.toLocaleDateString('en-US', { weekday: 'short' });
    const time = date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
    return `${day} ${time}`;
}

function showLoading(element) {
    element.innerHTML = '<div class="loading">Loading...</div>';
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.classList.add('show');
    setTimeout(() => {
        errorMessage.classList.remove('show');
    }, 5000);
}

function clearError() {
    errorMessage.classList.remove('show');
}

// Event Listeners
searchBtn.addEventListener('click', () => {
    const city = cityInput.value.trim();
    if (city) {
        fetchWeather(city);
    }
});

cityInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') {
        searchBtn.click();
    }
});

locationBtn.addEventListener('click', () => {
    if ('geolocation' in navigator) {
        locationBtn.textContent = '⏳';
        navigator.geolocation.getCurrentPosition(
            (position) => {
                const { latitude, longitude } = position.coords;
                fetchWeatherByCoordinates(latitude, longitude);
                locationBtn.textContent = '📍';
            },
            (error) => {
                showError('Location access denied: ' + error.message);
                locationBtn.textContent = '📍';
            }
        );
    } else {
        showError('Geolocation is not supported by your browser');
    }
});

// Initialize with London weather on page load
window.addEventListener('load', () => {
    fetchWeather('London');
});
