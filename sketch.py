import cv2

def pencil_sketch(image):
    # Convert the image to grayscale
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Invert the grayscale image
    inverted = 255 - gray

    # Apply Gaussian blur to the inverted image
    blurred = cv2.GaussianBlur(inverted, (21, 21), sigmaX=0, sigmaY=0)

    # Invert the blurred image
    inverted_blurred = 255 - blurred

    # Create the pencil sketch by combining the grayscale image with the inverted blurred image
    sketch = cv2.divide(gray, inverted_blurred, scale=256.0)

    return sketch

cap = cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to capture")
        break
    

    sketch_frame = pencil_sketch(frame)
    cv2.imshow('live_sketch', sketch_frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
