import cv2
import time
import numpy as np
from flask import Flask, render_template, Response, request, jsonify
from pose_detector import PoseDetector
from temporal_model import TemporalModel
from posture_logic import PostureAnalyzer
from visualizer import Visualizer
from pose_definitions import POSES

app = Flask(__name__)

# Global Variables
camera = None
detector = None
temporal_model = None
analyzer = None
visualizer = None
current_mode = "Tadasana"

def initialize_modules():
    global camera, detector, temporal_model, analyzer, visualizer
    print("Initializing Yoga Correction System Modules...")
    try:
        if detector is None:
            detector = PoseDetector()
        if temporal_model is None:
            temporal_model = TemporalModel()
        if analyzer is None:
            analyzer = PostureAnalyzer()
        if visualizer is None:
            visualizer = Visualizer()
            
        if camera is None:
            camera = cv2.VideoCapture(0)
            if not camera.isOpened():
                print("Error: Could not open webcam.")
            else:
                print("Webcam opened successfully.")
    except Exception as e:
        print(f"Error initializing modules: {e}")

# Initialize immediately
initialize_modules()

def generate_frames():
    global current_mode, camera
    
    # Ensure initialized
    if camera is None or not camera.isOpened():
        print("Camera not initialized. Attempting re-initialization...")
        initialize_modules()
        
    while True:
        if camera is None:
            # Create a black frame if camera failed
            blank_image = np.zeros((480, 640, 3), np.uint8)
            cv2.putText(blank_image, "Camera Error", (50, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
            ret, buffer = cv2.imencode('.jpg', blank_image)
            frame_bytes = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
            time.sleep(1)
            continue
            
        success, frame = camera.read()
        if not success:
            print("Failed to read frame.")
            break
        
        # Mirror for selfie view
        frame = cv2.flip(frame, 1)

        # Detect
        keypoints = detector.detect(frame)
        
        # Update Temporal (Optional)
        temporal_model.update_buffer(keypoints)
        _, action_conf = temporal_model.predict()

        # Analyze
        status, feedback, cg_point, posture_score = analyzer.analyze_pose(keypoints, current_mode)

        # Visualize
        visualizer.draw_skeleton(frame, keypoints)
        visualizer.draw_cog(frame, cg_point)
        visualizer.draw_feedback(frame, status, feedback, current_mode, action_conf, posture_score)

        # Encode
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/set_mode', methods=['POST'])
def set_mode():
    global current_mode
    data = request.json
    new_mode = data.get('mode')
    if new_mode:
        current_mode = new_mode
        print(f"Mode switched to: {current_mode}")
        return jsonify({"status": "success", "mode": current_mode})
    return jsonify({"status": "error", "message": "No mode provided"}), 400

@app.route('/get_poses')
def get_poses():
    # Return list of keys from POSES + Gym modes
    gym_modes = ["Squat", "Pushup", "Lunge"]
    all_poses = sorted(list(set(list(POSES.keys()) + gym_modes)))
    return jsonify(all_poses)

@app.route('/start_feed')
def start_feed():
    initialize_modules()
    return jsonify({"status": "success", "message": "Camera started"})

@app.route('/stop_feed')
def stop_feed():
    global camera
    if camera is not None:
        if camera.isOpened():
            camera.release()
        camera = None
    return jsonify({"status": "success", "message": "Camera stopped"})

if __name__ == '__main__':
    # Threaded=True prevents blocking, but for single video stream standard run is fine
    app.run(debug=True, host='0.0.0.0', port=5000)
