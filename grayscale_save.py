# ============================================================
# Grayscale Conversion & Image Saving using OpenCV
# A simple script to load an image, convert it to grayscale,
# and save the result to disk.
# ============================================================

import cv2  # OpenCV library for image processing
import os   # To handle file paths

# ------------------------------------------------------------
# Step 1: Load the original image
# ------------------------------------------------------------
# Replace 'input.jpg' with the path to your own image file
image_path = "input.jpg"

# Check if the file actually exists before trying to read it
if not os.path.exists(image_path):
    print(f"Oops! The file '{image_path}' was not found.")
    print("Please place an image named 'input.jpg' in the same folder, or update the path.")
    exit()

# Read the image from disk — OpenCV loads it in BGR format by default
img = cv2.imread(image_path)

# Just in case the image failed to load (maybe it's corrupted)
if img is None:
    print("Hmm, couldn't read the image. Is the file format supported?")
    exit()

print(f"Successfully loaded '{image_path}' — Shape: {img.shape}")

# ------------------------------------------------------------
# Step 2: Convert the image to grayscale
# ------------------------------------------------------------
# cv2.cvtColor takes the source image and a conversion code.
# COLOR_BGR2GRAY converts from Blue-Green-Red to a single grayscale channel.
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

print("Converted the image to grayscale. Looking good!")

# ------------------------------------------------------------
# Step 3: Save the grayscale image to disk
# ------------------------------------------------------------
# We'll save it as 'output_grayscale.jpg' in the same folder.
# OpenCV's imwrite picks the format based on the file extension.
output_path = "output_grayscale.jpg"
success = cv2.imwrite(output_path, gray_img)

if success:
    print(f"Saved grayscale image as '{output_path}'")
else:
    print("Uh-oh, something went wrong while saving the image.")

# ------------------------------------------------------------
# Optional: Display both images side by side
# ------------------------------------------------------------
# Uncomment the lines below if you want to preview the result.

# cv2.imshow("Original Image", img)
# cv2.imshow("Grayscale Image", gray_img)
# print("Press any key in the image window to close...")
# cv2.waitKey(0)        # Wait indefinitely for a key press
# cv2.destroyAllWindows()  # Clean up all OpenCV windows

print("Done! All steps completed successfully.")
