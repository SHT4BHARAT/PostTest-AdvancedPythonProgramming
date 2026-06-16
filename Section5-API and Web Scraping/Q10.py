import json
import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
    response = requests.get(url)
    
    if response.status_code == 200:
        users = response.json()
        
        print("User Details:")
        for user in users:
            print(f"Name: {user['name']} | Email: {user['email']} | Phone: {user['phone']}")
        
        
        with open('users.json', 'w') as file:
            json.dump(users, file, indent=4)
            
       
        print(f"\nTotal number of users fetched: {len(users)}")
    else:
        print(f"Failed to fetch data. Status code: {response.status_code}")

except requests.exceptions.RequestException as e:
    print(f"A network error occurred: {e}")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
