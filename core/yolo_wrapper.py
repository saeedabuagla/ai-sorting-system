import cv2
import numpy as np
from ultralytics import YOLO
import os

class YOLOProcessor:
    def __init__(self, model_path='yolov8n.pt'):
        """
        Initialize the YOLO model.
        :param model_path: Path to the .pt file. Defaults to yolov8n.pt (will download if missing).
        """
        self.model_path = model_path
        self.model = YOLO(self.model_path)

    def detect(self, frame, conf=0.5):
        """
        Perform detection on a single frame.
        :param frame: valid numpy array (image).
        :param conf: confidence threshold.
        :return: List of results (ultralytics Result objects).
        """
        if frame is None:
            return []
        
        # maintain aspect ratio or resize if needed? 
        # Ultralytics handles resizing internally usually.
        results = self.model(frame, conf=conf, verbose=False)
        return results

    def plot_results(self, results, frame):
        """
        Draw bounding boxes on the frame.
        :param results: results from detect()
        :param frame: original frame
        :return: annotated frame
        """
        if not results:
            return frame
        
        # Plotting is built-in to results, but we can do custom too.
        # For now, utilize built-in plot() which returns a BGR numpy array
        annotated_frame = results[0].plot()
        return annotated_frame

    def train_model(self, data_yaml, epochs=10):
        """
        Train the model.
        :param data_yaml: path to data.yaml
        :param epochs: number of epochs
        """
        results = self.model.train(data=data_yaml, epochs=epochs)
        return results
