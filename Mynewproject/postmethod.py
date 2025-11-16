import requests

Base_URL='https://jsonplaceholder.typicode.com/users'

data= {
    "name": "Sonam Soni",
    "username": "soni123",
    "email": "sonam.skills@pw.live"

    response = requests.posts(Base_URL, json=data)

    print("Entir")

}


