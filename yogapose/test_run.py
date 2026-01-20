
import cv2
import numpy as np
from pose_detector import PoseDetector
from temporal_model import TemporalModel
from posture_logic import PostureAnalyzer
from visualizer import Visualizer

def test_pipeline():
    print("Testing Pipeline...")
    
    # Mock Frame
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    
    # Init
    print("Initializing...")
    detector = PoseDetector()
    temporal = TemporalModel()
    analyzer = PostureAnalyzer()
    viz = Visualizer()
    
    # Run loop for 5 frames
    print("Running Loop...")
    for i in range(5):
        kps = detector.detect(frame)
        temporal.update_buffer(kps)
        cid, conf = temporal.predict()
        status, fb, cg = analyzer.analyze_pose(kps, "Tadasana")
        viz.draw_skeleton(frame, kps)
        viz.draw_feedback(frame, status, fb, "Tadasana")
        print(f"Frame {i}: Status={status}, FB={len(fb)}")
        
    print("Test Passed!")

if __name__ == "__main__":
    test_pipeline()
