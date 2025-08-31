import cv2
import pickle

img = cv2.imread('carPar.png')
width, height = 108, 48

# Try loading existing positions
try:
    with open("CarParkPos.pkl", "rb") as f:
        posList = pickle.load(f)
except:
    posList = []

# Mouse callback function
def mouseClick(events, x, y, flags, params):
    if events == cv2.EVENT_LBUTTONDOWN:
        posList.append((x, y))
    if events == cv2.EVENT_RBUTTONDOWN:
        for i, pos in enumerate(posList):
            x1, y1 = pos
            if x1 < x < x1 + width and y1 < y < y1 + height:
                posList.pop(i)
                break  

cv2.namedWindow("Image")
cv2.setMouseCallback("Image", mouseClick)

while True:
    img_display = img.copy()

    for pos in posList:
        cv2.rectangle(img_display, pos, (pos[0] + width, pos[1] + height), (0, 255, 0), 2)

    cv2.imshow("Image", img_display)

    # Quit with 'q' and save positions
    if cv2.waitKey(1) & 0xFF == ord('q'):
        with open("CarParkPos.pkl", "wb") as f:
            pickle.dump(posList, f)
        break

cv2.destroyAllWindows()
