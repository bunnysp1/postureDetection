import cv2
import numpy as np
import time
from pose_detector import PoseDetector
from visualizer import Visualizer
from data_collector import DataCollector

def collect_data():
    print("Initializing Data Collection...")
    detector = PoseDetector()
    viz = Visualizer()
    collector = DataCollector(output_file="yoga_poses_dataset.csv")
    
    cap = cv2.VideoCapture(0)
    
    current_label = "Tadasana" # Default
    collecting = False
    
    print("\nControls:")
    print("  'r': Start/Stop Recording")
    print("  'n': Next Label (Cycle: Tadasana -> Vrikshasana -> WarriorII -> DownwardDog -> Triangle)")
    print("  'q': Quit")
    
    labels = ["Tadasana", "Vrikshasana", "WarriorII", "DownwardDog", "Triangle", "Empty"]
    label_idx = 0
    
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        # 1. Detect
        keypoints = detector.detect(frame)
        
        # 2. Save Data if recording
        if collecting:
            collector.save_frame(keypoints)
            
        # 3. Visualize
        viz.draw_skeleton(frame, keypoints)
        
        # UI Overlay
        cv2.putText(frame, f"Label: {labels[label_idx]}", (10, 30), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        
        status_text = "RECORDING" if collecting else "PAUSED"
        color = (0, 0, 255) if collecting else (0, 255, 0)
        cv2.putText(frame, f"Status: {status_text}", (10, 70), 
                    cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
                    
        cv2.putText(frame, "Controls: 'r' Rec/Pause, 'n' Next Label, 'q' Quit", (10, 460),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
        
        cv2.imshow("Data Collector", frame)
        
        # Input Handling
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('r'):
            collecting = not collecting
            if collecting:
                collector.start_recording(labels[label_idx])
            else:
                collector.stop_recording()
        elif key == ord('n'):
            if collecting:
                print("Stop recording before switching labels.")
            else:
                label_idx = (label_idx + 1) % len(labels)
                print(f"Switched label to: {labels[label_idx]}")

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    collect_data()
