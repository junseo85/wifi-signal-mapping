import qrcode
from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import os
import math

# ---- Configuration ----
location_labels = [
    "A1", "A2", "A3", "A4", "A5",
    "B1", "B2", "B3", "B4", "B5",
    "C1", "C2", "C3", "C4", "C5",
    "D1", "D2", "D3", "D4", "D5"
]
qr_size = 200  # pixels
labels_per_row = 3
labels_per_col = 4
margin = 30  # pixels between QRs

output_pdf = "warehouse_qr_codes.pdf"
temp_dir = "qr_temp"
os.makedirs(temp_dir, exist_ok=True)

# ---- Font for label ----
try:
    font = ImageFont.truetype("arial.ttf", 24)
except:
    font = ImageFont.load_default()

# ---- Create QR code images with labels ----
img_files = []
for label in location_labels:
    qr = qrcode.make(label)
    qr = qr.resize((qr_size, qr_size), Image.LANCZOS)
    img = Image.new("RGB", (qr_size, qr_size + 40), "white")
    img.paste(qr, (0, 0))
    draw = ImageDraw.Draw(img)
    w, h = draw.textsize(label, font=font)
    draw.text(((qr_size - w) / 2, qr_size + 5), label, fill="black", font=font)
    fname = os.path.join(temp_dir, f"{label}.png")
    img.save(fname)
    img_files.append(fname)

# ---- Assemble PDF ----
c = canvas.Canvas(output_pdf, pagesize=A4)
page_width, page_height = A4
cell_width = (page_width - margin * 2) / labels_per_row
cell_height = (page_height - margin * 2) / labels_per_col

for i, fname in enumerate(img_files):
    row = (i // labels_per_row) % labels_per_col
    col = i % labels_per_row
    page = i // (labels_per_row * labels_per_col)
    if i % (labels_per_row * labels_per_col) == 0 and i != 0:
        c.showPage()
    x = margin + col * cell_width + (cell_width - qr_size) / 2
    y = page_height - (margin + (row + 1) * cell_height) + (cell_height - qr_size - 40) / 2 + 40
    c.drawImage(fname, x, y - 40, qr_size, qr_size + 40)
c.save()

# ---- Cleanup ----
for fname in img_files:
    os.remove(fname)
os.rmdir(temp_dir)

print(f"PDF '{output_pdf}' generated with {len(location_labels)} QR codes.")