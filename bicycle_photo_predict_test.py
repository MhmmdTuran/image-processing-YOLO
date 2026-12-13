from ultralytics import YOLO

model = YOLO("bicycle_predict_model.pt")

results = model.predict("test1.jpg",save=True)
results = model.predict("test2.jpg",save=True)
results = model.predict("test3.jpg",save=True)
results = model.predict("test4.jpg",save=True)

results[0].show()