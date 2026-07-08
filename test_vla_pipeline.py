import sys
import os
import urllib.request

# Import our modules
from vla_perception import VLAPerception
from vla_controller import VLAController
from vla_navigation_node import VLANavigationNode

def download_test_image():
    # URL of a farm-like scene with a tractor
    image_url = "https://images.unsplash.com/photo-1592982537447-6f2c6c0a1a8c?q=80&w=640&auto=format&fit=crop"
    image_path = "test_farm_scene.jpg"
    if not os.path.exists(image_path):
        print("Downloading test image...")
        urllib.request.urlretrieve(image_url, image_path)
    return image_path

def main():
    print("=== VLA Instruction-Driven Navigation System Test ===\n")
    
    # 1. Initialize modules
    perception = VLAPerception()
    # Assuming the test image is 640 width based on the unsplash crop
    controller = VLAController(image_width=640, image_height=426)
    node = VLANavigationNode(perception, controller)
    
    # 2. Download a test image
    image_path = download_test_image()
    print(f"Test image ready: {image_path}")
    
    # 3. Test different instructions on the same image
    instructions = [
        "red tractor",
        "trees",
        "cow", # Should not be in the image
    ]
    
    for instruction in instructions:
        node.process_instruction_callback(image_path, instruction)
        print("-" * 50)
        
if __name__ == "__main__":
    main()
