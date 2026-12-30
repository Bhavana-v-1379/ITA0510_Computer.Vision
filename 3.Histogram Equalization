
import cv2
import numpy as np

# Read the image
path = r"C:\Users\Bhava\OneDrive\ドキュメント\ComputerVision_Lab\cv image.jpg"

img = cv2.imdecode(np.fromfile(path, dtype=np.uint8), cv2.IMREAD_COLOR)

# Check whether the image is loaded
if img is None:
    print("Error: Image not found!")

else:
    # Convert image to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Apply Histogram Equalization
    equalized_img = cv2.equalizeHist(gray_img)

    # Display grayscale and equalized images
    cv2.imshow("Grayscale Image", gray_img)
    cv2.imshow("Histogram Equalized Image", equalized_img)

    # Position images side by side
    cv2.moveWindow("Grayscale Image", 100, 100)
    cv2.moveWindow("Histogram Equalized Image", 750, 100)

    # Wait for a key press and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
