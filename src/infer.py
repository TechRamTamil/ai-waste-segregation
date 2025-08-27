from ultralytics import YOLO
from PIL import Image

# Path to trained model (replace with actual path if different)
MODEL_PATH = "yolov8n.pt"


# Load YOLO model
model = YOLO(MODEL_PATH)

def infer_image(image: Image.Image) -> str:
    """
    Run inference on a PIL image and return the predicted waste class.
    """
    try:
        # Run YOLO model prediction
        results = model.predict(image)

        # Extract class name from first result
        if results and len(results[0].boxes) > 0:
            class_id = int(results[0].boxes.cls[0].item())
            label = model.names[class_id]
            return label
        else:
            return "Unknown"
    except Exception as e:
        return f"Error during inference: {e}"
