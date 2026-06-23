# GOAL
# ------
# Detect objects
# ↓
# Count each category
# ↓
# Display:
#
# Person:
# Bottle:
# Chair:

import cv2
from ultralytics import YOLO


model=YOLO("yolov8n.pt")
results=model(r"C:\Users\fasna\OneDrive\Pictures\img.jpg")
annotated=results[0].plot()
inventory={}

for box in results[0].boxes:
    class_id=int(box.cls)
    object_name=model.names[class_id]

    if object_name in inventory:
        inventory[object_name]+=1
    else:
        inventory[object_name]=1

print("\n---Inventory count---")
for name,count in inventory.items():
    print(f"{name}: {count}")

y_position = 40

for name,count in inventory.items():
    cv2.putText(annotated,f"{name}:{count}",(10, y_position),cv2.FONT_HERSHEY_SIMPLEX,1,(0, 0, 255),2)

    y_position += 30

cv2.imshow("smart_object_inventory_counter",annotated)
cv2.waitKey(0)
cv2.destroyAllWindows()