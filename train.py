import argparse
from ultralytics import YOLO
p = argparse.ArgumentParser()
p.add_argument("--data", required=True)
p.add_argument("--epochs", type=int, default=30)
a = p.parse_args()
YOLO("yolo11n.pt").train(data=a.data, epochs=a.epochs, imgsz=640, fliplr=0.5, degrees=10)
