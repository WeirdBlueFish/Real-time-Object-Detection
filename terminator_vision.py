from ultralytics import YOLO
import cv2
import sys
import time

print("--- 1. Loading AI Model... ---")

model = YOLO("yolov8n.pt") 

print("--- 2. Starting Camera with macOS Driver... ---")


cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

cap.set(3, 640)
cap.set(4, 480)
time.sleep(1) 

if not cap.isOpened():
    print("❌ ERROR. Cam not Found")
    sys.exit()

print("📷 Cam On ...")

# شمارنده خطا
fail_count = 0

while True:
    success, img = cap.read()
    
    if not success:
        fail_count += 1
        print(f"⚠️ Empty Frame ({fail_count}/10) - TryAgain...")
        time.sleep(0.1)
        if fail_count > 10:
            print("❌ ERROR")
            break
        continue
    
    fail_count = 0

    try:
        results = model(img, stream=True, device='cpu', verbose=False)
        for r in results:
            img = r.plot()
            
        cv2.imshow('Terminator Vision', img)
        
    except Exception as e:
        print(f"Error in AI: {e}")

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
print("--- END ---")