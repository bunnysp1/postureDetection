import tensorflow as tf
from tensorflow.keras import layers, models, utils
import numpy as np
import pandas as pd
from collections import deque
import os
import json
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
class TemporalModel:
    def __init__(self, sequence_length=30, num_keypoints=17, num_classes=2, model_path="posture_model.h5"):
        self.sequence_length = sequence_length
        self.input_shape = (sequence_length, num_keypoints * 2) # x,y for each keypoint
        self.num_classes = num_classes
        self.model_path = model_path
        
        # Buffer to store frame data
        self.buffer = deque(maxlen=sequence_length)
        
        # Load or Build Model
        self.model = self._build_model()
        if os.path.exists(model_path):
            print(f"Loading Temporal Model weights from {model_path}...")
            try:
                self.model.load_weights(model_path)
                self.has_weights = True
            except Exception as e:
                print(f"Error loading weights: {e}")
                self.has_weights = False
        else:
            print("No pre-trained weights found. Model will run in 'untrained' mode (random output).")
            print("Please run training script to enable accurate temporal classification.")
            self.has_weights = False

    def _build_model(self):
        inputs = layers.Input(shape=self.input_shape)
        x = layers.LSTM(64, return_sequences=True)(inputs)
        x = layers.Dropout(0.2)(x)
        x = layers.LSTM(32)(x)
        x = layers.Dropout(0.2)(x)
        x = layers.Dense(16, activation="relu")(x)
        outputs = layers.Dense(self.num_classes, activation="softmax")(x)
        
        model = models.Model(inputs, outputs)
        model.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        return model

    def update_buffer(self, keypoints):
        """
        Add a new frame of keypoints to the buffer.
        Keypoints shape: [17, 3] (y, x, score)
        We only take (y, x). Flatten to [34].
        """
        # Flatten and keep only y,x
        flat_kps = keypoints[:, :2].flatten() # [34]
        self.buffer.append(flat_kps)

    def predict(self):
        """
        Returns class_id, confidence
        If buffer is not full, returns None.
        """
        if len(self.buffer) < self.sequence_length:
            return None, 0.0
        
        if not self.has_weights:
            # Placeholder if no model trained
            return -1, 0.0
            
        # Prepare input batch [1, 30, 34]
        input_data = np.array(list(self.buffer))
        input_data = np.expand_dims(input_data, axis=0)
        
        prediction = self.model.predict(input_data, verbose=0)
        class_id = np.argmax(prediction)
        confidence = prediction[0][class_id]
        
        return class_id, confidence

    def train(self, dataset_path, epochs=10, batch_size=32):
        """
        Train the model using the dataset at dataset_path (CSV).
        """
        if not os.path.exists(dataset_path):
            print(f"Dataset not found: {dataset_path}")
            return

        print("Loading dataset...")
        df = pd.read_csv(dataset_path)
        
        # Prepare sequences
        X = []
        y = []
        
        # We need to create sequences for each label group continuously
        # to avoid mixing end of one recording with start of another if they are not continuous
        # But for simplicity, assuming data is grouped by label and we just slide window
        # A better way is to group by label, then slide.
        
        unique_labels = df['label'].unique()
        print(f"Found labels: {unique_labels}")
        
        # Encode labels
        self.le = LabelEncoder()
        df['label_encoded'] = self.le.fit_transform(df['label'])
        self.classes_ = self.le.classes_
        self.num_classes = len(self.classes_)
        
        # Save label mapping
        self._save_label_mapping()
        
        # Rebuild model if classes changed
        self.model = self._build_model()
        
        feature_cols = [c for c in df.columns if c.startswith('x_') or c.startswith('y_')]
        
        for label_code in df['label_encoded'].unique():
            # Get all frames for this label
            label_df = df[df['label_encoded'] == label_code]
            values = label_df[feature_cols].values
            
            if len(values) < self.sequence_length:
                print(f"Not enough data for label {self.le.inverse_transform([label_code])[0]}")
                continue
                
            # Create sliding windows
            for i in range(len(values) - self.sequence_length):
                seq = values[i : i + self.sequence_length]
                X.append(seq)
                y.append(label_code)
                
        X = np.array(X)
        y = np.array(y)
        
        if len(X) == 0:
            print("No sequences created. Collect more data.")
            return

        print(f"Training on {len(X)} sequences...")
        
        # Split
        X_train, X_val, y_train, y_val = train_test_split(X, y, test_size=0.2, random_state=42)
        
        # Train
        history = self.model.fit(
            X_train, y_train,
            epochs=epochs,
            batch_size=batch_size,
            validation_data=(X_val, y_val)
        )
        
        self.model.save_weights(self.model_path)
        self.has_weights = True
        print(f"Model saved to {self.model_path}")
        return history

    def _save_label_mapping(self):
        mapping = {int(i): str(label) for i, label in enumerate(self.classes_)}
        with open("model_classes.json", "w") as f:
            json.dump(mapping, f)
            
    def load_label_mapping(self):
        if os.path.exists("model_classes.json"):
            with open("model_classes.json", "r") as f:
                mapping = json.load(f)
            self.classes_ = [mapping[str(i)] for i in range(len(mapping))]
            self.num_classes = len(self.classes_)
            # Rebuild model head if needed (not easy dynamically without rebuilding whole model)
            # For now, assuming fixed architecture or rebuild in init
            return True
        return False
        
    def get_class_name(self, class_id):
        if hasattr(self, 'classes_') and class_id < len(self.classes_):
            return self.classes_[class_id]
        return str(class_id)
