import requests
import json
import time
import random

def simulate_inflight_data():
    return {
        "Autopilot Status": random.choice(["Enabled", "Disabled"]),
        "Cabin Pressure": random.choice(["Stable", "Fluctuating"]),
        "Wi-Fi Usage": f"{random.randint(100, 500)}MB"
    }

def update_inflight_every_5_seconds():
    url = 'http://localhost:8080/update_inflight'

    print("⏳ Updating in-flight data every 5 seconds...")
    try:
        while True:
            inflight_data = simulate_inflight_data()
            response = requests.post(url, json=inflight_data)
            if response.status_code == 200:
                print(f"✅ Updated: {inflight_data}")
            else:
                print(f"❌ Error: Status Code {response.status_code}")
            time.sleep(5)
    except KeyboardInterrupt:
        print("\n🛑 Stopped by user.")

if __name__ == '__main__':
    update_inflight_every_5_seconds()
