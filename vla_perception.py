import torch
from transformers import pipeline
from PIL import Image

class VLAPerception:
    def __init__(self):
        print("Loading VLA Model (OWL-ViT) for Zero-Shot Object Detection...")
        # Use pipeline for zero-shot object detection
        self.detector = pipeline(task="zero-shot-object-detection", model="google/owlvit-base-patch32")
        print("Model loaded successfully.")

    def process_image_and_instruction(self, image_path, instruction):
        """
        Takes an image path and a text instruction (e.g., "red tractor")
        Returns the bounding box with the highest score.
        """
        image = Image.open(image_path).convert("RGB")
        
        # The detector expects a list of text queries
        predictions = self.detector(
            image,
            candidate_labels=[instruction],
        )
        
        if not predictions:
            return None
        
        # Find the prediction with the highest score
        best_prediction = max(predictions, key=lambda x: x['score'])
        
        # Thresholding (e.g., score > 0.1)
        if best_prediction['score'] < 0.1:
            return None
            
        return best_prediction['box']
