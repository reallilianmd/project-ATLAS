from ultralytics import YOLO
import cv2

model = YOLO("yolo26n.pt")

cap = cv2.VideoCapture("demo.mp4")

while True:
    ret, frame = cap.read()

    if not ret:
        break

    results = model(frame)

    counts = {}

    for result in results:
        for box in result.boxes:

            class_id = int(box.cls[0])
            name = result.names[class_id]

            counts[name] = counts.get(name, 0) + 1

    print(counts)

    cv2.imshow("YOLO", results[0].plot())

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()