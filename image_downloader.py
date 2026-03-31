# https://unsplash.com/napi/search/photos?page=1&query=office
from threading import Thread
from multiprocessing import Process 
import json
import requests
import time

class ImageDownloader(Process) : 
    
    def __init__(self , queries , images ) : 
        super(ImageDownloader , self).__init__()
        self.queries = queries
        self.previus_query = None
        self.images = images

    def run(self) : 
        query = self.queries.get()
        print("Querry : " , query )
        while query is not None :

            if self.previus_query == query :
                query = self.queries.get()
                print("same query is requested")
                continue 

            url = f"https://unsplash.com/napi/search/photos?page=1&query={query}"

            r =  requests.get(url , stream = True)
            if r.status_code == 200 :
                response = r.json()

                #print(response)
                
                results = response["results"]
                if len(results) > 0 :
                    self.__donwload_image(results[0])
            else : 
                print("Image counldnt be downloaded")
            
            query = self.queries.get()
            self.previus_query = query


    def __donwload_image(self , image) : 
        urls = image["urls"]
        row = urls['raw']
        print(row)

        res = requests.get(row , stream=True)
        if res.status_code == 200 : 
            res.raw.decode_content = True

            x = row.split('?')
            image_name = x[0].split('/')[-1]

            file_name = f"images/{image_name}.jpg"

            with open(file_name , "wb") as f :
                f.write(res.content)
            self.images.put(file_name)
            print ("Image successfully saved")
        else :
            print("Image coundnt saved")
