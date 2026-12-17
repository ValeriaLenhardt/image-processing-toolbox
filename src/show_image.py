"""Displays an image using matplotlib and shows some basic information about the image."""

import numpy as np 
import matplotlib.pyplot as plt 
from skimage import data

image = data.camera()  # image is a 512x512 uint8 array with values from 0 to 255.

print("Shape:", image.shape) 
print("Data type:", image.dtype) 
print("Minimum value:", image.min()) 
print("Maximum value:", image.max()) 

plt.imshow(image, cmap='gray')  # display in grayscale; default colormap (viridis) would show false colors.
plt.show() 

