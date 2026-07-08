# Vision-Language-Action (VLA) Instruction-Driven Semantic Navigation

This project implements the core "AI Brain" for an instruction-driven semantic navigation system, designed for autonomous robots (such as agricultural robots) operating in unstructured environments. 

By integrating a Vision-Language Model (VLM) with robot control logic, the system allows a robot to understand natural language instructions (e.g., "Find the red tractor") and automatically navigate towards the target using visual servoing.

## Features

- **Zero-Shot Perception**: Uses Hugging Face's `OWL-ViT` to detect objects in the robot's camera view based purely on natural language prompts, requiring no prior bounding-box training for specific objects.
- **Visual Servoing Controller**: Translates 2D bounding boxes into robust velocity commands (`geometry_msgs/Twist`), guiding the robot to approach the target and correct its orientation.
- **ROS 2 Architecture**: Structured as a ROS 2 node, demonstrating readiness for deployment in simulation environments (like Gazebo or Isaac Sim) and real-world scenarios.

## Project Structure

- `vla_perception.py`: The vision-language perception module.
- `vla_controller.py`: The action and control module.
- `vla_navigation_node.py`: The ROS 2 node integration.
- `test_vla_pipeline.py`: A local testing script to validate the pipeline without a full ROS 2 physics simulation.

## Setup & Installation

1. Clone this repository.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Pipeline

You can test the VLA brain locally by running the test script. It will download a sample image and process several semantic navigation instructions.

```bash
python test_vla_pipeline.py
```
