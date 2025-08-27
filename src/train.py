from ultralytics import YOLO


# Edit these paths
DATA_YAML = 'dataset/data.yaml' # See note below
MODEL = 'yolov8n.pt' # lightweight; pick yolov8n for speed


if __name__ == '__main__':
# Prepare small YAML for ultralytics if not already created.
# Example dataset/data.yaml content:
# train: ../dataset/images/train
# val: ../dataset/images/val
# nc: 3
# names: ['plastic','paper','organic']


model = YOLO(MODEL)
# Train for a small number of epochs for prototype
model.train(data=DATA_YAML, epochs=30, imgsz=640, batch=8)
# Best weights saved to runs/train/exp/weights/best.pt -- move to models/best.pt