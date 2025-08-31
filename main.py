import cv2
import pickle
import cvzone
import numpy as np

# Load video and positions
cap = cv2.VideoCapture('carPark.mp4')

with open("CarParkPos.pkl", "rb") as f:
    posList = pickle.load(f)

width, height = 108, 48

# Check parking slot occupancy
def checkParkingSpace(imgPro, imgDraw):
    freeSpaces = 0
    for pos in posList:
        x, y = pos
        imgCrop = imgPro[y:y + height, x:x + width]
        count = cv2.countNonZero(imgCrop)

        if count < 800:
            color = (0, 255, 0)  # Green = Free
            thickness = 5
            freeSpaces += 1
        else:
            color = (0, 0, 255)  # Red = Occupied
            thickness = 2

        cv2.rectangle(imgDraw, pos, (x + width, y + height), color, thickness)
        cvzone.putTextRect(imgDraw, str(count), (x, y + height - 3), scale=1, thickness=2, offset=0)

    # Display count of free spaces
    cvzone.putTextRect(imgDraw, f'Free: {freeSpaces}/{len(posList)}', (50, 50), scale=2, thickness=3, offset=10)

while True:
    # Loop video
    if cap.get(cv2.CAP_PROP_POS_FRAMES) == cap.get(cv2.CAP_PROP_FRAME_COUNT):
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)

    success, img = cap.read()
    if not success:
        break

    imgDraw = img.copy()

    # Preprocessing
    imgGray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    imgBlur = cv2.GaussianBlur(imgGray, (3, 3), 1)
    imgThreshold = cv2.adaptiveThreshold(imgBlur, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                         cv2.THRESH_BINARY_INV, 25, 16)
    imgMedian = cv2.medianBlur(imgThreshold, 5)
    imgDilate = cv2.dilate(imgMedian, np.ones((3, 3), np.uint8), iterations=1)

    # Check space and draw on image
    checkParkingSpace(imgDilate, imgDraw)

    # Display result
    cv2.imshow("Parking Detection", imgDraw)
    if cv2.waitKey(10) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()