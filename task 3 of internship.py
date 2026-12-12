
import cv2
from ultralytics import YOLO

model = YOLO("yolo11n-pose.pt")

image = cv2.imread("pic.jpg")
results = model(image)
result_image = results[0].plot()

cv2.imwrite(r"D:\python programs\result.jpg", result_image)
print("its done! result.jpg is save")

cv2.imshow("Pose Detection", result_image)
cv2.waitKey(0)
cv2.destroyAllWindows()
