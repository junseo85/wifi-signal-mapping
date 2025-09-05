# WiFi Warehouse Mapper

This project helps you map WiFi signal strength in a warehouse using QR codes as location markers.

## Features

- Scan QR codes with your laptop webcam to mark locations.
- Automatically logs WiFi signal strength with each scan.
- Visualizes results as a grid heatmap (no floor plan needed).

## Setup

1. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

2. **Print and place QR codes**  
   Use any online QR code generator to create QR codes for each location label (like "A1", "B2", etc). Place them at known spots in the warehouse.

3. **Run data collection**

   ```bash
   python collect_signal.py
   ```

   - Scan each QR code at each location. The script logs signal strength and location.

4. **Visualize results**

   ```bash
   python visualize_grid.py
   ```

   - See a heatmap of WiFi signal strength by location.

## Notes

- For Windows, Linux, and macOS. Some WiFi adapter drivers may not support signal querying; test on your device first.
- If `pywifi` does not work on your OS, you may need to adjust the signal scanning method in `collect_signal.py`.