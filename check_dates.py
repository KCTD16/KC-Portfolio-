import requests

url = "https://data.police.uk/api/crime-last-updated"

response = requests.get(url)
if response.status_code == 200:
    data = response.json()
    print(f"The latest available data in the API is from: {data['date']}")
else:
    print("Could not fetch the latest date.")


