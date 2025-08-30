import cv2
from cvzone.HandTrackingModule import HandDetector

# Start webcam
cap = cv2.VideoCapture(0)

# Initialize hand detector
detector = HandDetector(detectionCon=0.8, maxHands=2)

while True:
    success, img = cap.read()
    if not success:
        break

    # Detect hands and draw landmarks
    hands, img = detector.findHands(img)

    if hands:
        for hand in hands:
            # Get all 21 landmarks
            lmList = hand["lmList"]
            
            # Bounding box info (x, y, w, h)
            bbox = hand["bbox"]
            
            # Center of the hand
            centerPoint = hand["center"]
            
            # Left or Right hand
            handType = hand["type"]

            # Example: Print position of index fingertip
            print(f"{handType} Hand - Index Tip: {lmList[8]}")

    cv2.imshow("Hand Tracking", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
