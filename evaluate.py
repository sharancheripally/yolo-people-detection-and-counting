import argparse
from ultralytics import YOLO
p = argparse.ArgumentParser()
p.add_argument("--data", required=True)
p.add_argument("--weights", required=True)
a = p.parse_args()
m = YOLO(a.weights).val(data=a.data)
print(m.results_dict)
