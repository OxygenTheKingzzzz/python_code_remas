import requests
import pprint
import os
os.system('cls')
user_input=input("Enter the name of a city or country:")

r=requests.get(Url).json()
print(r)
pprint.pprint(r)