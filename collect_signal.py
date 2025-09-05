import cv2
from pyzbar import pyzbar
import time
import csv
import pywifi
from pywifi import const

def get_wifi_signal(interface=None):
    wifi = pywifi.PyWiFi()
    if interface is None:
        iface = wifi.interfaces()[0]
    else:
        iface = wifi.interfaces()[interface]
    iface.scan()
    time.sleep(1)
    results = iface.scan_results()
    # Find currently connected network
    if iface.status() == const.IFACE_CONNECTED:
        bssid = iface.network_profile().bssid if iface.network_profile() else None
        for network in results:
            if bssid is None or network.bssid == bssid:
                return network.signal
    if results:
        return results[0].signal  # fallback: strongest signal
    return None

def scan_qr():
    cap = cv2.VideoCapture(0)
    print("Press 'q' to quit.")
    scanned = set()
    with open('signal_log.csv', 'w', newline='') as csvfile:
        fieldnames = ['timestamp', 'location', 'signal_strength']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        while True:
            ret, frame = cap.read()
            if not ret:
                break
            qrcodes = pyzbar.decode(frame)
            for qr in qrcodes:
                location = qr.data.decode('utf-8')
                if location not in scanned:
                    signal = get_wifi_signal()
                    ts = time.strftime("%Y-%m-%d %H:%M:%S")
                    print(f"Scanned: {location} | Signal: {signal} dBm")
                    writer.writerow({'timestamp': ts, 'location': location, 'signal_strength': signal})
                    scanned.add(location)
            cv2.imshow("QR Scanner - Press 'q' to quit", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    scan_qr()