import requests

Base_URL='https://jsonplaceholder.typicode.com/users/1'
response = requests.get(Base_URL) #triger the get method

data = response.json() #convert respornce into json

print('name: ', data['name'])
print('UserName: ', data['username'])
print('Address: ', data['address']['streets'])
    data['address ']['suite']
    data['address']['city']

#to run this program in windows
#setup venv: python -m venv myenv
#activate: myenv\scripts\activate
#pip install requests
#pythons get-method.py

#to run this program in linux and mac
#setup venv: python3 -m venv myenv