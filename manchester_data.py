import requests

# Manchester City Centre (Piccadilly Gardens area)
LAT = "51.5074"
LNG = "-0.1278"
# UK Police data usually lags by 1-2 months. 
# We'll try November 2025.
DATE = "2025-10" 

url = f"https://data.police.uk/api/crimes-street/all-crime?lat={LAT}&lng={LNG}&date={DATE}"

def fetch_manchester_crime():
    print(f"Connecting to UK Police API for LONDON Test ({DATE})...")
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            crimes = response.json()
            count = len(crimes)
            
            print(f"--- SUCCESS ---")
            print(f"Total crimes found at Target Location: {count}")
            print(f"First 3 incidents found:")
            
            for crime in crimes[:3]:
                print(f"- Type: {crime['category']} | Location: {crime['location']['street']['name']}")
        else:
            print(f"Failed to connect. Error code: {response.status_code}")
            
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    fetch_manchester_crime()