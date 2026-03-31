import weather_check
import image_downloader
from multiprocessing import Queue
import time

api_key = "f4f748f30fc2fb51883f0ca42be1c914"
city = "Colombo"

queries = Queue()
weather = {}
images = Queue()

if __name__ == "__main__" : 
    print ("Starting the dynamic wallpaper")
    weather_engine = weather_check.Weather_check(city , api_key , queries)
    downloader = image_downloader.ImageDownloader(queries , images)

    weather_engine.start()
    downloader.start()
    weather_engine.join()
    downloader.join()