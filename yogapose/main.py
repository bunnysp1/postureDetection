
import cv2
import sys
import time
import keyboard # Optional, but cv2.waitKey is standard
from pose_detector import PoseDetector
from temporal_model import TemporalModel
from posture_logic import PostureAnalyzer
from visualizer import Visualizer

def main():
    print("Initializing Yoga Correction System...")
    
    # 1. Initialize Modules
    try:
        detector = PoseDetector()
        temporal_model = TemporalModel()
        analyzer = PostureAnalyzer()
        visualizer = Visualizer()
    except Exception as e:
        print(f"Error initializing modules: {e}")
        return

    # 2. Open Camera
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # Create Fullscreen Window
    window_name = "Yoga Posture Corrector (Press 'q' to Exit, 't' for Tadasana, 'v' for Vrikshasana)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)

    current_mode = "Tadasana"
    
    print("System Ready. Starting Loop...")

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Failed to grab frame.")
            break
            
        # Mirror the frame for selfie-view
        frame = cv2.flip(frame, 1)
        
        # 3. Detect Pose
        # keypoints: [17, 3] (y, x, s)
        keypoints = detector.detect(frame)
        
        # 4. Update Temporal Model (Buffer)
        temporal_model.update_buffer(keypoints)
        
        # 5. Temporal Prediction (Optional/Future specific action classification)
        # Returns class_id, confidence
        action_class, action_conf = temporal_model.predict()
        
        # 6. Posture Analysis
        status, feedback, cg_point = analyzer.analyze_pose(keypoints, current_mode)
        
        # 7. Visualize
        visualizer.draw_skeleton(frame, keypoints)
        visualizer.draw_cog(frame, cg_point)
        visualizer.draw_feedback(frame, status, feedback, current_mode, action_conf)
        
        # Display
        cv2.imshow(window_name, frame)
        
        # Controls
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('t'):
            current_mode = "Tadasana"
        elif key == ord('v'):
            current_mode = "Vrikshasana"

    cap.release()
    cv2.destroyAllWindows()
    print("Exiting.")

if __name__ == "__main__":
    main()
