# region imports
from AlgorithmImports import *
# endregion
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

# Create the plot and draw the line
fig, ax = plt.subplots(figsize=(10,10))
ax.plot(W[W_symbols[0]], 'b-')

# Load the PNG file
img = Image.open('KO.png')

# Rotate the image 270 degrees
img_rotated = img.rotate(90, expand=True)

# Scale the image to half size
width, height = img_rotated.size
img_scaled = img_rotated.resize((width // 3, height // 3), Image.LANCZOS)

# Convert the scaled and rotated image to a numpy array
img_array = np.array(img_scaled)

# Calculate the extent of the image
img_height, img_width = img_array.shape[:2]
extent_width = img_width / 100  # Scale factor for width
extent_height = img_height / 100  # Scale factor for height

# Calculate the position to place the middle of the left edge at (10,10)
left = 61
bottom = 61 - extent_height / 2
right = left + extent_width
top = bottom + extent_height

# Add the scaled and rotated image to the plot
im = ax.imshow(img_array, extent=[left, right, bottom, top])

# Set the plot limits
#ax.set_xlim(0, 20)
#ax.set_ylim(0, 20)

# Display the plot
plt.show()

# Save the figure
plt.savefig('output_plot.png', dpi=300, bbox_inches='tight')
