import requests
import json

def update_pre_departure():
    print("Enter new Pre-Departure Info:")
    data = {
        "Aircraft Status": input("Aircraft Status: "),
        "Passenger Boarding Number": input("Passenger Boarding Number: "),
        "Fueling": input("Fueling: "),
        "Door State": input("Door State: "),
        "Push Back Time": input("Push Back Time (e.g. 13:45): ")
    }

    try:
        response = requests.post('http://localhost:8080/update', json=data)
        if response.status_code == 200:
            print("✅ Info successfully updated.")
        else:
            print(f"❌ Failed to update: {response.status_code}")
    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    update_pre_departure()
