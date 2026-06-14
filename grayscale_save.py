import cv2
import os

# load the image
image_path = "input.jpg"

if not os.path.exists(image_path):
    print(f"File not found: {image_path}")
    exit()

img = cv2.imread(image_path)

if img is None:
    print("Couldn't read the image.")
    exit()

print(f"Loaded: {image_path} | shape: {img.shape}")

# convert to grayscale
gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

print("Converted to grayscale.")

# save it
output_path = "output_grayscale.jpg"
saved = cv2.imwrite(output_path, gray_img)

if saved:
    print(f"Saved: {output_path}")
else:
    print("Failed to save.")

# show images (uncomment to preview)
# cv2.imshow("Original", img)
# cv2.imshow("Grayscale", gray_img)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

print("Done.")
