
import numpy as np
import math
from utils import Config, calculate_angle
from pose_definitions import POSES

class PostureAnalyzer:
    def __init__(self):
        self.prev_cg = None
        self.stability_counter = 0

    def get_cg(self, keypoints):
        """
        Compute Center of Gravity (Right now approximating with Hip Midpoint).
        Returns (y, x)
        """
        left_hip = keypoints[Config.KEYPOINT_DICT['left_hip']][:2]
        right_hip = keypoints[Config.KEYPOINT_DICT['right_hip']][:2]
        mid_hip = (left_hip + right_hip) / 2
        return mid_hip

    def analyze_stability(self, keypoints):
        """
        Checks if the user is stable or swaying.
        'Anti-Gravity' check: Alignment of Head-Shoulders-Hips-Ankles against vertical axis.
        """
        cg = self.get_cg(keypoints)
        status = "Stable"
        
        # 1. Sway Detection (Temporal Stability)
        if self.prev_cg is not None:
            # Calculate movement of CG
            dist = np.linalg.norm(cg - self.prev_cg)
            if dist > 0.02: # Threshold for sway (normalized coord)
                self.stability_counter += 1
            else:
                self.stability_counter = max(0, self.stability_counter - 1)
        
        if self.stability_counter > 10:
            status = "Unstable / Swaying"

        self.prev_cg = cg
        
        # 2. Leaning / Anti-Gravity Check
        # Check vertical alignment of Nose vs Hip Midpoint
        nose = keypoints[Config.KEYPOINT_DICT['nose']][:2]
        
        # x-difference (Horizontal deviation)
        lean_diff = nose[1] - cg[1] 
        
        lean_status = "Centered"
        if lean_diff > 0.05:
            lean_status = "Leaning Left" # In image coords, right is larger X
        elif lean_diff < -0.05:
            lean_status = "Leaning Right"
            
        return status, lean_status, cg

    def check_generic_pose(self, keypoints, mode_name):
        """
        Checks a pose defined in POSES dictionary.
        """
        if mode_name not in POSES:
            return False, ["Pose data not found"]

        pose_data = POSES[mode_name]
        kp_dict = Config.KEYPOINT_DICT
        feedback = []
        is_correct = True
        scores = []

        for check in pose_data["angles"]:
            # Extract keypoint indices
            idx1 = kp_dict.get(check["j1"])
            idx2 = kp_dict.get(check["j2"])
            idx3 = kp_dict.get(check["j3"])

            if idx1 is None or idx2 is None or idx3 is None:
                continue

            # Calculate actual angle
            angle = calculate_angle(keypoints[idx1][:2], 
                                    keypoints[idx2][:2], 
                                    keypoints[idx3][:2])
            
            # Check against target
            target = check["target"]
            tolerance = check["tolerance"]
            
            diff = abs(angle - target)
            
            # Simple Feedback Logic
            if diff > tolerance:
                is_correct = False
                feedback.append(f"{check['msg']} (Got {int(angle)}°, Need {target}°)")
            
            # Scoring
            scores.append(self.calculate_score(angle, target, tolerance))

        avg_score = sum(scores) / len(scores) if scores else 0
        return is_correct, feedback, avg_score

    # ... Gym Logic kept manually as they might have specific repetition logic later ...

    def check_squat(self, keypoints):
        """Squat Analysis."""
        kp = Config.KEYPOINT_DICT
        r_knee_angle = calculate_angle(keypoints[kp['right_hip']][:2], 
                                       keypoints[kp['right_knee']][:2], 
                                       keypoints[kp['right_ankle']][:2])
        r_hip_angle = calculate_angle(keypoints[kp['right_shoulder']][:2], 
                                      keypoints[kp['right_hip']][:2], 
                                      keypoints[kp['right_knee']][:2])
        feedback = []
        is_correct = True
        if r_knee_angle > 110:
             feedback.append("Go Lower (Bend Knees)")
             is_correct = False
        elif r_knee_angle < 70:
             feedback.append("Too Low") 
        if r_hip_angle < 50:
             feedback.append("Keep Chest Up")
             is_correct = False
             
        score = self.calculate_score(r_knee_angle, 90, 30)
        return is_correct, feedback, score

    def check_pushup(self, keypoints):
        """Pushup Analysis."""
        kp = Config.KEYPOINT_DICT
        body_angle = calculate_angle(keypoints[kp['right_shoulder']][:2], 
                                     keypoints[kp['right_hip']][:2], 
                                     keypoints[kp['right_ankle']][:2])
        feedback = []
        is_correct = True
        if body_angle < 160:
             feedback.append("Straighten Back")
             is_correct = False
        score = self.calculate_score(body_angle, 180, 20)
        return is_correct, feedback, score

    def check_lunge(self, keypoints):
        """Lunge Analysis."""
        kp = Config.KEYPOINT_DICT
        r_knee_angle = calculate_angle(keypoints[kp['right_hip']][:2], 
                                       keypoints[kp['right_knee']][:2], 
                                       keypoints[kp['right_ankle']][:2])
        l_knee_angle = calculate_angle(keypoints[kp['left_hip']][:2], 
                                       keypoints[kp['left_knee']][:2], 
                                       keypoints[kp['left_ankle']][:2])
        feedback = []
        is_correct = True
        front_knee_good = (70 < r_knee_angle < 110) or (70 < l_knee_angle < 110)
        if not front_knee_good:
             feedback.append("Bend Front Knee to ~90 deg")
             is_correct = False
        
        # Score based on best knee
        score_r = self.calculate_score(r_knee_angle, 90, 30)
        score_l = self.calculate_score(l_knee_angle, 90, 30)
        return is_correct, feedback, max(score_r, score_l)

    def calculate_score(self, angle, target, tolerance=30):
        """
        Calculates a score 0-100 based on how close angle is to target.
        """
        diff = abs(angle - target)
        if diff < 10:
            return 100
        elif diff < tolerance:
            return 100 - ((diff - 10) / (tolerance - 10)) * 50
        else:
            return max(0, 50 - (diff - tolerance))

    def analyze_pose(self, keypoints, current_mode="Tadasana"):
        """
        Main routing function.
        """
        # Global Stability Check
        res_stable, res_lean, cg_point = self.analyze_stability(keypoints)
        
        feedback = []
        is_correct = False
        posture_score = 0
        
        # Route to specific checks
        if current_mode == "Squat":
            is_correct, specific_fb, posture_score = self.check_squat(keypoints)
            feedback.extend(specific_fb)
        elif current_mode == "Pushup":
            is_correct, specific_fb, posture_score = self.check_pushup(keypoints)
            feedback.extend(specific_fb)
        elif current_mode == "Lunge":
            is_correct, specific_fb, posture_score = self.check_lunge(keypoints)
            feedback.extend(specific_fb)
        elif current_mode in POSES:
             is_correct, specific_fb, posture_score = self.check_generic_pose(keypoints, current_mode)
             feedback.extend(specific_fb)
        else:
            # Fallback or undefined
            feedback.append(f"No logic for {current_mode}")

        # Combine Feedback
        final_status = "Correct" if is_correct else "Incorrect"
        
        if res_stable != "Stable":
            feedback.append(res_stable)
            posture_score -= 10
        if res_lean != "Centered":
            feedback.append(res_lean)
            posture_score -= 10
            
        return final_status, feedback, cg_point, int(max(0, min(100, posture_score)))

