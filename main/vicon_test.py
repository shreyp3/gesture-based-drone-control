import requests
import time

firebase_url = "https://vicon-drone-project-default-rtdb.firebaseio.com/marker.json"  # Replace with your actual URL

while True:
    try:
        response = requests.get(firebase_url)
        data = response.json()

        if data:
            for key, marker_data in data.items():
                marker = marker_data.get("marker", "Unknown")
                x = marker_data.get("x", 0)
                y = marker_data.get("y", 0)
                z = marker_data.get("z", 0)

                print(f"{marker}: X={x:.2f}, Y={y:.2f}, Z={z:.2f}")
                
                # TODO: Add logic to control drone here

    except Exception as e:
        print("Error fetching data:", e)

    time.sleep(0.1)
