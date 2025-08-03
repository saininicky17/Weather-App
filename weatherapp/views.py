from django.shortcuts import render
from django.contrib import messages
import requests
import datetime

def home(request):
    city = request.POST.get('city', '').strip()
    
    if not city:
        messages.error(request, 'Please enter a city name.')
        day = datetime.date.today()
        image_url = 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600'
        return render(request, 'weatherapp/index.html', {
            'description': 'N/A', 
            'icon': '01d', 
            'temp': 'N/A', 
            'day': day, 
            'city': 'Default City', 
            'exception_occurred': True,
            'image_url': image_url
        })
    
    image_url = 'https://images.pexels.com/photos/3008509/pexels-photo-3008509.jpeg?auto=compress&cs=tinysrgb&w=1600'
    
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=be6afdf6abf65b04a73e27ea89955178'
    PARAMS = {'units':'metric'}

    try:
        data_weather = requests.get(url, params=PARAMS).json()
        
        if 'weather' not in data_weather:
            messages.error(request, f'Weather data for "{city}" is not available.')
            day = datetime.date.today()
            return render(request, 'weatherapp/index.html', {
                'description': 'N/A', 
                'icon': '01d', 
                'temp': 'N/A', 
                'day': day, 
                'city': city, 
                'exception_occurred': True,
                'image_url': image_url
            })

        API_KEY = 'AIzaSyB1PLmlyTmZWIY74WfH7657_0aN-ZXQdVg'
        SEARCH_ENGINE_ID = 'f65da95ee02b3425c'
        
        queries = [
            f'famous landmarks in {city}',
            f'{city} city skyline',
            f'high quality photo of {city}',
            f'{city} tourist spot'
        ]
        
        found_image = False
        for query in queries:
            city_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&searchType=image&imgSize=xlarge"
            data_image = requests.get(city_url).json()
            search_items = data_image.get("items")
            
            if search_items:
                image_url = search_items[0]['link']
                found_image = True
                break 
        
        
        description = data_weather['weather'][0]['description']
        icon = data_weather['weather'][0]['icon']
        temp = data_weather['main']['temp']
        day = datetime.date.today()

        return render(request, 'weatherapp/index.html', {
            'description': description, 
            'icon': icon, 
            'temp': temp, 
            'day': day, 
            'city': city, 
            'exception_occurred': False,
            'image_url': image_url
        })
    
    except requests.exceptions.RequestException as e:
        messages.error(request, f'Error retrieving weather data: {e}')
        day = datetime.date.today()
        return render(request, 'weatherapp/index.html', {
            'description': 'N/A', 
            'icon': '01d', 
            'temp': 'N/A', 
            'day': day, 
            'city': city, 
            'exception_occurred': True,
            'image_url': image_url
        })