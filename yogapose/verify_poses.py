from posture_logic import PostureAnalyzer
from pose_definitions import POSES
import numpy as np
from utils import Config

def verify():
    print("Initializing Analyzer...")
    try:
        analyzer = PostureAnalyzer()
    except Exception as e:
        print(f"Failed to init analyzer: {e}")
        return

    print(f"Verifying {len(POSES)} defined poses...")
    
    # Create dummy keypoints (17 points, y,x,conf)
    # Use random values to avoid potential division by zero if all are same
    dummy_keypoints = np.random.rand(17, 3)

    failures = []
    
    for pose_name in POSES:
        try:
            # We just check if it runs
            status, feedback, cg, score = analyzer.analyze_pose(dummy_keypoints, pose_name)
        except Exception as e:
            print(f"CRASH: {pose_name} - {e}")
            failures.append((pose_name, str(e)))

    if not failures:
        print(f"SUCCESS: Verified {len(POSES)} poses. Logic validates key and angle names correctly.")
    else:
        print(f"FAIL: {len(failures)} poses failed.")
        for f in failures:
            print(f"  {f[0]}: {f[1]}")

if __name__ == "__main__":
    verify()
