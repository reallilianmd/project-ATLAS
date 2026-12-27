import cv2
import numpy as np

cap = cv2.VideoCapture("demo.mp4")

# making my window not look like shit (not cropped but full quality)

# FIXED

# cv2.namedWindow("img", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("img", 1280, 720)

# cv2.namedWindow("fgmask", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("fgmask", 1280, 720)

# cv2.namedWindow("frameCopy", cv2.WINDOW_NORMAL)
# cv2.resizeWindow("frameCopy", 1280, 720)

# create a background object
backgroundObject = cv2.createBackgroundSubtractorMOG2(history=2)
kernel = np.ones((3,3),np.uint8)
kernel2 = None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    fgmask = backgroundObject.apply(frame)
    _, fgmask = cv2.threshold(fgmask, 20, 255, cv2.THRESH_BINARY)
    fgmask = cv2.erode(fgmask, kernel, iterations=1)
    fgmask = cv2.dilate(fgmask, kernel2, iterations=6)

    # detect the countors
    countors, _ = cv2.findContours(fgmask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    frameCopy = frame.copy()

    # loop inside the countor and search for bigger ones

    for cnt in countors:
        if cv2.contourArea(cnt) > 2000:

            # get the area coordinates
            x, y, width, height = cv2.boundingRect(cnt)

            # draw a rectangle round the area
            cv2.rectangle(frameCopy, (x,y), (x+width, y+height), (0,0,255), 2)

            # write a text near the object
            cv2.putText(frameCopy, "car detected", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.3, (0,255,0), 1, cv2.LINE_AA)


    cv2.imshow("fgmask", fgmask)
    cv2.imshow("frameCopy", frameCopy)
    cv2.imshow("img", frame)

    if cv2.waitKey(1) == ord('q'):
        break


cap.release()
cv2.destroyAllWindows() 