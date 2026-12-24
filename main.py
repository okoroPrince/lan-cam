# this is the main file for my lan camera application 
import requests 

url = 'http://192.168.0.114:8080/shot.jpg'

try:
    response = requests.get(url, timeout = 5)
    response.raise_for_status()
    with open('test.jpg', 'wb') as file:
        file.write(response.content)
except Exception as err:
    print(f"Error occured: {err}")

