import sys
import os
import cv2
import numpy as np

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.yolo_wrapper import YOLOProcessor

def test_yolo():
    print("Initializing YOLO...")
    try:
        processor = YOLOProcessor('yolov8n.pt') 
        print("Model initialized.")
    except Exception as e:
        print(f"Failed to init model: {e}")
        return

    # Create a dummy image
    img = np.zeros((640, 640, 3), dtype=np.uint8)
    cv2.rectangle(img, (100, 100), (200, 200), (255, 255, 255), -1) # White box

    print("Running detection...")
    results = processor.detect(img)
    print(f"Detections found: {len(results)}")
    
    # Just print first result info
    for r in results:
        print(r.boxes.data)

    print("Test Complete.")

if __name__ == "__main__":
    test_yolo()
