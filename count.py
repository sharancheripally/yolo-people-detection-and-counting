import argparse
import cv2
from ultralytics import YOLO

def run(source, weights):
    model = YOLO(weights)
    previous = {}
    up = down = 0
    for result in model.track(source=source, stream=True, persist=True, classes=[0], tracker="bytetrack.yaml"):
        frame = result.plot()
        line = frame.shape[0] // 2
        cv2.line(frame, (0,line), (frame.shape[1],line), (0,255,255), 2)
        if result.boxes.id is not None:
            for box, ident in zip(result.boxes.xyxy.tolist(), result.boxes.id.int().tolist()):
                y = (box[1]+box[3])/2
                side = y >= line
                if ident in previous and previous[ident] != side:
                    down += int(side)
                    up += int(not side)
                previous[ident] = side
        cv2.putText(frame, f"Up: {up} Down: {down}", (15,35), 0, 1, (0,255,0), 2)
        cv2.imshow("People counter", frame)
        if cv2.waitKey(1) & 255 == ord("q"):
            break
    cv2.destroyAllWindows()

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--source", default="0")
    p.add_argument("--weights", default="yolo11n.pt")
    a = p.parse_args()
    run(int(a.source) if a.source.isdigit() else a.source, a.weights)
