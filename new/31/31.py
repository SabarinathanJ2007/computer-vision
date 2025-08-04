import cv2

def segment_image(image_path, threshold):
    # Load the image in grayscale
    image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    
    # Check if the image was loaded successfully
    if image is None:
        print(f"Error: Couldn't load image at '{image_path}'. Please check the file path and try again.")
        return
    
    # Show the original image
    cv2.imshow("Original Image", image)
    
    # Apply thresholding (example segmentation step)
    _, segmented = cv2.threshold(image, threshold, 255, cv2.THRESH_BINARY)
    
    # Show the segmented image
    cv2.imshow("Segmented Image", segmented)
    
    cv2.waitKey(0)
    cv2.destroyAllWindows()

# Use raw string (r"") or double backslashes to avoid escape sequence issues
image_path = r"C:\Users\Dell\Downloads\image.jpeg"
segment_image(image_path, 127)
