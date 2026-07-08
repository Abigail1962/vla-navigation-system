class VLAController:
    def __init__(self, image_width=640, image_height=480):
        self.image_width = image_width
        self.image_height = image_height
        
        # Define areas: left, center, right
        self.center_margin = 0.3 * self.image_width # 30% of width in the center is considered "centered"
        self.center_left_bound = (self.image_width / 2) - (self.center_margin / 2)
        self.center_right_bound = (self.image_width / 2) + (self.center_margin / 2)
        
    def calculate_action(self, bbox):
        """
        bbox format: {'xmin': int, 'ymin': int, 'xmax': int, 'ymax': int}
        """
        if bbox is None:
            return {"linear_velocity": 0.0, "angular_velocity": 0.5, "action_name": "SEARCHING (Spinning in place)"}
            
        # Calculate bounding box center
        bbox_center_x = (bbox['xmin'] + bbox['xmax']) / 2
        
        angular_velocity = 0.0
        linear_velocity = 0.0
        action_name = ""
        
        if bbox_center_x < self.center_left_bound:
            # Object is on the left
            angular_velocity = 0.3
            linear_velocity = 0.1
            action_name = "TURN LEFT"
        elif bbox_center_x > self.center_right_bound:
            # Object is on the right
            angular_velocity = -0.3
            linear_velocity = 0.1
            action_name = "TURN RIGHT"
        else:
            # Object is centered, move forward
            angular_velocity = 0.0
            linear_velocity = 0.5
            action_name = "MOVE FORWARD"
            
        # Stop condition: if bounding box takes up more than 60% of the image height, we are very close
        bbox_height = bbox['ymax'] - bbox['ymin']
        if bbox_height > (self.image_height * 0.6):
            linear_velocity = 0.0
            angular_velocity = 0.0
            action_name = "STOP (Reached Target)"
            
        return {"linear_velocity": linear_velocity, "angular_velocity": angular_velocity, "action_name": action_name}
