# Real-time people detection and counting

Counting detections in individual frames does not tell us how many people have passed through an entrance. The same person may appear in hundreds of frames. This project combines YOLO detection with ByteTrack to associate detections over time and count crossings of a virtual line.

## Approach

The detector predicts bounding boxes and confidence scores for people. ByteTrack associates boxes across frames and assigns track IDs. The counter stores the previous side of the line for each ID; a change of side indicates a crossing. Upward and downward crossings are counted separately.

```text
Video / webcam -> YOLO -> ByteTrack -> line crossing -> annotated video
```

## Files

| File | Purpose |
| --- | --- |
| count.py | Video inference and crossing counts |
| train.py | Fine-tune pretrained YOLO weights |
| evaluate.py | Validation precision, recall and mAP |
| requirements.txt | Python dependencies |

## Running locally

Python 3.10 or 3.11 is recommended.

```bash
pip install -r requirements.txt
python count.py --source 0
python count.py --source entrance.mp4
```

Press Q to stop. The first run downloads pretrained weights.

## Training

Use a public person-detection dataset in YOLO format, with normalized bounding boxes and person as class zero. Keep training and validation videos separate to avoid leakage between adjacent frames.

```bash
python train.py --data path/to/data.yaml --epochs 30
python evaluate.py --data path/to/data.yaml --weights runs/detect/train/weights/best.pt
```

The training script applies horizontal flips and small rotations. Evaluation reports detection metrics; these do not directly measure counting accuracy. Counting accuracy should be checked against manually annotated crossing events.

## Limitations

Occlusion, ID switches and movement near the counting line can produce incorrect counts. The system counts crossing events rather than unique visitors. GPU training and video benchmarks have not yet been run for this repository. This is an independent implementation, not company source code.
