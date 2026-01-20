import csv
import os
import time
import numpy as np

class DataCollector:
    def __init__(self, output_file="pose_dataset.csv"):
        self.output_file = output_file
        self.is_recording = False
        self.current_label = None
        self.frame_count = 0
        
        # Check if file exists to write header
        if not os.path.exists(self.output_file):
            self._write_header()
            
    def _write_header(self):
        # Header: label, keypoint_0_y, keypoint_0_x, ... keypoint_16_y, keypoint_16_x
        header = ["label"]
        for i in range(17):
            header.append(f"y_{i}")
            header.append(f"x_{i}")
        
        with open(self.output_file, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(header)
            
    def start_recording(self, label):
        self.current_label = label
        self.is_recording = True
        print(f"Started recording for label: {label}")
        
    def stop_recording(self):
        self.is_recording = False
        self.current_label = None
        print("Stopped recording.")
        
    def save_frame(self, keypoints):
        """
        keypoints: [17, 3] (y, x, score) or [17, 2] (y, x)
        """
        if not self.is_recording or self.current_label is None:
            return
        
        # Flatten keypoints (y, x) only
        row = [self.current_label]
        for kp in keypoints:
            row.append(kp[0]) # y
            row.append(kp[1]) # x
            
        with open(self.output_file, mode='a', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(row)
            
        self.frame_count += 1
        if self.frame_count % 10 == 0:
            print(f"Collected {self.frame_count} frames so far...")
