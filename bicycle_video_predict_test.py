from ultralytics import YOLO
import cv2

model = YOLO("bicycle_predict_model.pt")


video_path = "bicycle_video_test1.mp4"
output_path = "result_bicycle_test1.mp4"

cap = cv2.VideoCapture(video_path)
fps = cap.get(cv2.CAP_PROP_FPS)
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
fourcc = cv2.VideoWriter_fourcc(*"mp4v")
out = cv2.VideoWriter(output_path, fourcc, fps, ( width, height))

while cap.isOpened():
    ret,frame = cap.read()
    
    if not ret:
        break
    
    result = model.predict(source=frame, save=False, imgsz=640, conf=0.25, iou=0.50)
    
    annotated_frame = result[0].plot()
    
    out.write(annotated_frame)
    
    
cap.release()
out.release()

print(f"Sonuçlar Kaydedildi: {output_path}")
