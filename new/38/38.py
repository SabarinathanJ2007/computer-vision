import cv2

def count_faces(image_path):
    # Load the image
    image = cv2.imread(image_path)
    
    # Check if image was loaded successfully
    if image is None:
        print(f"Error: Could not load image from {image_path}")
        return 0  # Or handle it however you want
    
    # Convert to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    
    # Load face cascade
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    # Detect faces
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
    
    # Draw rectangles
    for (x, y, w, h) in faces:
        cv2.rectangle(image, (x, y), (x+w, y+h), (0, 255, 0), 2)
    
    print(f"Number of faces detected: {len(faces)}")
    
    cv2.imshow("Faces", image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    
    return len(faces)

# Example usage
image_path = r"C:\Users\Dell\Downloads\image.jpeg"  # Adjust path accordingly
count_faces(image_path)
