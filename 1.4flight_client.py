import requests

def get_inflight_events():
    try:
        url = 'http://localhost:8080/inflight'
        response = requests.get(url)

        if response.status_code == 200:
            data = response.json()
            print("In-Flight Events:")
            for key, value in data.items():
                print(f"{key}: {value}")
        else:
            print(f"Failed to retrieve data. Status Code: {response.status_code}")
    except Exception as e:
        print(f"Error occurred: {e}")

if __name__ == '__main__':
    get_inflight_events()
