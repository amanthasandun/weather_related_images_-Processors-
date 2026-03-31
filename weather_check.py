from threading import Thread
from multiprocessing import Process
import requests
import json
import time

class Weather_check(Process) :
    

    def __init__(self , city , api_key ,queries ,delay = 5 ) : 
        super(Weather_check , self).__init__()
        self.city  = city 
        self.api_key = api_key
        self.delay = delay
        self.queries = queries

    def run (self) :
        while True : 
            weather = self.__get_weather_report(self.city , self.api_key)
            # self.__update_weather_obj(weather)
            self.queries.put(weather)

            # print("weather is : " , weather)
            time.sleep(self.delay)

    def __update_weather_obj(self , weather) : 
        for attr in ['id' , 'main' , 'description' , 'icon'] : 
            self.weather[attr] = weather[attr]

    def __get_weather_report (self , city , api_key):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"
        response = requests.get(url)
        if response.status_code == 200 :
            json_content =  response.json()
            weather = json_content["weather"]
            if weather :
                return weather[0]