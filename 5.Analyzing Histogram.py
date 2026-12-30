
import cv2
import numpy as np
import matplotlib.pyplot as plt

# Read the image
path = r"C:\Users\Bhava\OneDrive\ドキュメント\ComputerVision_Lab\cv image.jpg"

img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)

# Check whether the image is loaded
if img is None:
    print("Error: Image not found!")

else:
    # Split the image into B, G and R channels
    blue, green, red = cv2.split(img)

    # Calculate histograms
    blue_hist = cv2.calcHist([blue], [0], None, [256], [0, 256])
    green_hist = cv2.calcHist([green], [0], None, [256], [0, 256])
    red_hist = cv2.calcHist([red], [0], None, [256], [0, 256])

    # Display original image
    cv2.imshow("Original Image", img)

    # Plot color histograms
    plt.figure(figsize=(10, 5))

    plt.plot(blue_hist, color='blue', label='Blue')
    plt.plot(green_hist, color='green', label='Green')
    plt.plot(red_hist, color='red', label='Red')

    plt.title("Color Histogram Analysis")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])
    plt.legend()
    plt.grid()

    plt.show()

    # Close image window
    cv2.destroyAllWindows()
