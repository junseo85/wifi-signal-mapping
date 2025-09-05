import qrcode
import os

# List your warehouse location labels here (e.g., grid locations)
location_labels = [
    "A1", "A2", "A3", "A4", "A5",
    "B1", "B2", "B3", "B4", "B5",
    "C1", "C2", "C3", "C4", "C5",
    "D1", "D2", "D3", "D4", "D5"
]

output_dir = "qr_codes"
os.makedirs(output_dir, exist_ok=True)

for label in location_labels:
    img = qrcode.make(label)
    img.save(os.path.join(output_dir, f"{label}.png"))
    print(f"Generated QR for {label}")

print(f"All QR codes saved in folder: {output_dir}")