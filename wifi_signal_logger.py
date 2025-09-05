import subprocess
import time
import csv

def get_wifi_signal(interface="wlan0"):
    try:
        result = subprocess.run(['iwconfig', interface], capture_output=True, text=True)
        for line in result.stdout.split('\n'):
            if 'Signal level=' in line:
                return int(line.split('Signal level=')[1].split(' dBm')[0])
    except Exception as e:
        print(f"Error: {e}")
    return None

with open('signal_log.csv', 'w', newline='') as csvfile:
    fieldnames = ['timestamp', 'location', 'signal_strength']
    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
    writer.writeheader()

    print("Enter location labels as you walk. Press Enter to skip or type 'quit' to exit.")
    while True:
        location = input("Location label: ")
        if location.lower() == 'quit':
            break
        signal = get_wifi_signal()
        ts = time.strftime("%Y-%m-%d %H:%M:%S")
        if signal is not None and location:
            writer.writerow({'timestamp': ts, 'location': location, 'signal_strength': signal})
            print(f"{ts}: {location} - {signal} dBm")
        else:
            print("Could not get signal or location label was empty.")