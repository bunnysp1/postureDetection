
import tensorflow as tf
import tensorflow_hub as hub
import numpy as np
import cv2
from utils import Config

class PoseDetector:
    def __init__(self):
        print("Loading MoveNet from TensorFlow Hub...")
        # Load the model
        self.model = hub.load(Config.MOVENET_URL)
        self.movenet = self.model.signatures['serving_default']
        print("MoveNet Model Loaded Successfully!")

    def detect(self, frame):
        """
        Runs MoveNet on a single image frame.
        Args:
            frame: OpenCV BGR or RGB image.
        Returns:
            keypoints: [17, 3] numpy array (y, x, score) normalized [0, 1]
        """
        # Ensure RGB
        img_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        
        # Resize and Pad image to Input Size (Required by MoveNet)
        # expand_dims adds the batch dimension [1, H, W, 3]
        image = tf.cast(tf.image.resize_with_pad(
            tf.expand_dims(img_rgb, axis=0), Config.INPUT_SIZE, Config.INPUT_SIZE
        ), dtype=tf.int32)

        # Run Inference
        results = self.movenet(image)
        # Output is [1, 1, 17, 3]
        keypoints = results['output_0'].numpy()[0, 0, :, :]
        
        return keypoints
