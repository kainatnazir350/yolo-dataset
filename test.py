from ultralytics import YOLO
import cv2

# model load
model = YOLO(r"C:\Users\ESHOP\Desktop\yolo-dataset\runs\detect\train-5\weights\best.pt")

# prediction
results = model.predict(
    source=r"C:\Users\ESHOP\Desktop\yolo-dataset\download.jpeg",
    conf=0.1,
    show=False
)

# result image with boxes
img = results[0].plot()

# show image
cv2.imshow("Result", img)
cv2.waitKey(0)
cv2.destroyAllWindows()