from django.shortcuts import render
from django.http import StreamingHttpResponse
from core.yolo_wrapper import YOLOProcessor
import cv2
import threading
import time

# Global processor instance
processor = None

def get_processor():
    global processor
    if processor is None:
        # Defaults to yolov8n.pt. In production, this path comes from settings or DB.
        processor = YOLOProcessor()
    return processor

def index(request):
    """Render the dashboard."""
    return render(request, 'dashboard/index.html', {'page': 'dashboard'})

def media_library(request):
    """Render the media library page."""
    return render(request, 'dashboard/media_library.html', {'page': 'media_library'})

def configure(request):
    """Render the configuration page."""
    return render(request, 'dashboard/configure.html', {'page': 'configure'})

def gen_frames():
    """Generator for MJPEG stream."""
    cap = cv2.VideoCapture(0) # Open default camera
    
    # If generic webcam fails, we might mock it or try index 1
    if not cap.isOpened():
        print("Error: Could not open video source.")
        return

    proc = get_processor()

    while True:
        try:
            success, frame = cap.read()
            if not success:
                break
            
            # Run detection
            results = proc.detect(frame)
            
            # Plot results on frame
            annotated_frame = proc.plot_results(results, frame)

            # Encode header
            ret, buffer = cv2.imencode('.jpg', annotated_frame)
            frame_bytes = buffer.tobytes()
            
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
        except Exception as e:
            print(f"Error in stream: {e}")
            break
    
    cap.release()

def video_feed(request):
    """Streaming route."""
    return StreamingHttpResponse(gen_frames(),
                                 content_type='multipart/x-mixed-replace; boundary=frame')
