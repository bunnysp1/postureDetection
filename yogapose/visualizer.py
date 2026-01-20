
import cv2
import numpy as np
from utils import Config

class Visualizer:
    def __init__(self):
        pass

    def draw_skeleton(self, frame, keypoints, confidence_threshold=0.3):
        h, w, c = frame.shape
        
        # Draw Edges
        for edge in Config.EDGES:
            p1, p2 = edge
            y1, x1, s1 = keypoints[p1]
            y2, x2, s2 = keypoints[p2]
            
            if s1 > confidence_threshold and s2 > confidence_threshold:
                cv2.line(frame, 
                         (int(x1 * w), int(y1 * h)), 
                         (int(x2 * w), int(y2 * h)), 
                         (0, 255, 0), 2)
        
        # Draw Keypoints
        for kp in keypoints:
            y, x, s = kp
            if s > confidence_threshold:
                cv2.circle(frame, (int(x * w), int(y * h)), 4, (0, 0, 255), -1)

    def draw_cog(self, frame, cg_point):
        """Draw Center of Gravity"""
        h, w, _ = frame.shape
        y, x = cg_point
        center = (int(x * w), int(y * h))
        
        # Draw Crosshair
        cv2.drawMarker(frame, center, (255, 0, 0), markerType=cv2.MARKER_CROSS, markerSize=20, thickness=2)
        cv2.putText(frame, "COG", (center[0] + 10, center[1]), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 0, 0), 1)

    def draw_feedback(self, frame, status, feedback_list, mode_name, temporal_conf=0.0, posture_score=0):
        h, w, _ = frame.shape
        
        # Panel Background
        cv2.rectangle(frame, (0, 0), (300, h), (0, 0, 0), -1)
        
        # Header
        cv2.putText(frame, f"MODE: {mode_name}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        
        # Score Display
        score_color = (0, 255, 0) if posture_score > 80 else (0, 165, 255) if posture_score > 50 else (0, 0, 255)
        cv2.putText(frame, f"SCORE: {posture_score}%", (10, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.8, score_color, 2)
        
        # Status
        color = (0, 255, 0) if status == "Correct" else (0, 0, 255)
        cv2.putText(frame, f"STATUS: {status}", (10, 100), cv2.FONT_HERSHEY_SIMPLEX, 0.6, color, 2)
        
        # Feedback Messages
        y_pos = 140
        for msg in feedback_list:
            cv2.putText(frame, f"- {msg}", (10, y_pos), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (100, 255, 255), 1)
            y_pos += 25
            
        # Temporal Model Confidence (if available)
        if temporal_conf > 0:
            cv2.putText(frame, f"AI Conf: {temporal_conf:.2f}", (10, h - 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)
