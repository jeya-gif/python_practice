import requests

BASE_URL = "http://127.0.0.1:5000/users"

#GET
print("GET USERS")
response = requests.get(BASE_URL)
print(response.json())

#POST
print("\nADD USER")
new_user = {"id": 3, "name": "Sara", "role": "Designer"}
requests.post(BASE_URL, json=new_user)

#PUT
print("\nUPDATE USER")
updated_data = {"name": "Sara S", "role": "Senior Designer"}
requests.put(f"{BASE_URL}/3", json=updated_data)

#DELETE
print("\nDELETE USER")
requests.delete(f"{BASE_URL}/2")

#FINAL DATA
print("\nFINAL USERS")
response = requests.get(BASE_URL)
print(response.json())
