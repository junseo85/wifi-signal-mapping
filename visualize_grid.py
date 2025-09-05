import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# You should define your warehouse grid here
# Example: locations are ["A1", "A2", "A3", "B1", "B2", "B3"]
grid_rows = ["A", "B", "C", "D"]
grid_cols = ["1", "2", "3", "4", "5"]

def label_to_coords(label):
    row, col = label[0], label[1:]
    try:
        y = grid_rows.index(row)
        x = grid_cols.index(col)
        return x, y
    except ValueError:
        return None

data = pd.read_csv('signal_log.csv')
data['coords'] = data['location'].apply(label_to_coords)
data = data.dropna(subset=['coords'])

grid = np.full((len(grid_rows), len(grid_cols)), np.nan)

for _, row in data.iterrows():
    x, y = row['coords']
    grid[y, x] = row['signal_strength']

plt.figure(figsize=(8, 6))
c = plt.imshow(grid, cmap='RdYlGn', origin='upper', vmin=-90, vmax=-30)
plt.colorbar(c, label='WiFi Signal Strength (dBm)')
plt.xticks(np.arange(len(grid_cols)), grid_cols)
plt.yticks(np.arange(len(grid_rows)), grid_rows)
plt.title('Warehouse WiFi Signal Strength Heatmap')
plt.xlabel('Column')
plt.ylabel('Row')
for y in range(len(grid_rows)):
    for x in range(len(grid_cols)):
        if not np.isnan(grid[y, x]):
            plt.text(x, y, int(grid[y, x]), ha='center', va='center', color='black', fontsize=9)

plt.tight_layout()
plt.show()