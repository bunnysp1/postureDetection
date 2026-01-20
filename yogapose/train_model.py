from temporal_model import TemporalModel
import os

def run_training():
    dataset_file = "yoga_poses_dataset.csv"
    model_file = "posture_model.h5"
    
    if not os.path.exists(dataset_file):
        print(f"Error: Dataset {dataset_file} not found.")
        print("Please run 'collect_data.py' first to generate training data.")
        return
        
    print(f"Starting training using {dataset_file}...")
    model = TemporalModel(model_path=model_file)
    
    # Train
    history = model.train(dataset_file, epochs=20, batch_size=16)
    
    if history:
        print("Training Complete!")
        print(f"Model saved to {model_file}")
    else:
        print("Training Failed (possibly insufficient data).")

if __name__ == "__main__":
    run_training()
