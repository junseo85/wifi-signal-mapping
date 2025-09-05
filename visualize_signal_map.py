import matplotlib.pyplot as plt
import pandas as pd
import matplotlib.image as mpimg

# Load your floor plan image
floor_plan_img = mpimg.imread('warehouse_floorplan.png')

# Example: map location labels to (x, y) coordinates
location_coords = {
    'A1': (100, 150),
    'A2': (200, 150),
    # ... add all your location labels with their coordinates
}

# Load collected data
data = pd.read_csv('signal_log.csv')
data['coords'] = data['location'].map(location_coords)
data = data.dropna(subset=['coords'])

# Prepare the plot
plt.figure(figsize=(10, 8))
plt.imshow(floor_plan_img, extent=[0, floor_plan_img.shape[1], floor_plan_img.shape[0], 0])

# Overlay scatter plot
for _, row in data.iterrows():
    x, y = row['coords']
    plt.scatter(x, y, c='red', s=abs(row['signal_strength'])*2, alpha=0.6)
    plt.text(x, y, f"{row['signal_strength']} dBm", fontsize=8)

plt.title('WiFi Signal Strength Map')
plt.axis('off')
plt.show()