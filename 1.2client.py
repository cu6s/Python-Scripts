import requests

def get_pre_departure_info():
    try:
        # URL of the HTTP server
        url = 'http://localhost:8080/predeparture'

        # Send GET request
        response = requests.get(url)

        # Check response status
        if response.status_code == 200:
            # Parse JSON response
            data = response.json()
            print("Pre-Departure Information:")
            for key, value in data.items():
                print(f"{key}: {value}")
        else:
            print(f"Failed to retrieve data. Status Code: {response.status_code}")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == '__main__':
    get_pre_departure_info()

