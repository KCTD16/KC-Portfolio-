import requests

# THE SCOUTING REPORT: London Benchmark (Piccadilly/Manchester data is currently lagging)
LAT = "51.5074"
LNG = "-0.1278"
DATE = "2025-10" 

# THE PLAYBOOK: Using the 'crimes-street' endpoint for high-volume data
url = f"https://data.police.uk/api/crimes-street/all-crime?lat={LAT}&lng={LNG}&date={DATE}"

def fetch_crime_analytics():
    """
    Fetches crime data from the UK Police API and performs category analysis.
    """
    print(f"--- STARTING DATA AUDIT ---")
    print(f"Target: London Benchmark (Trafalgar Square) | Date: {DATE}")
    
    try:
        response = requests.get(url)
        
        if response.status_code == 200:
            crimes = response.json()
            total_count = len(crimes)
            
            # THE LOGIC: Use a SET to isolate unique crime categories
            unique_categories = set()
            for crime in crimes:
                unique_categories.add(crime['category'])
            
            print(f"--- SUCCESS ---")
            print(f"Total Incidents Found: {total_count}")
            print(f"Unique Categories Identified: {len(unique_categories)}")
            print("-" * 30)
            
            # THE OUTPUT: Print categories in alphabetical order
            for category in sorted(unique_categories):
                print(f"- {category}")
                
        elif response.status_code == 400:
            print("❌ ERROR 400: Bad Request. Check your Latitude/Longitude format.")
        else:
            print(f"❌ CONNECTION FAILED: Status Code {response.status_code}")
            
    except Exception as e:
        print(f"❌ SYSTEM ERROR: {e}")

if __name__ == "__main__":
    fetch_crime_analytics()