# Bisiklet Tespit Projesi

Bu proje, Ultralytics YOLO ile bisiklet tespiti yapar. Fotoğraf ve video üzerinde tahmin örnekleri içerir.

## Kurulum

Python ortamında gerekli paketleri yükleyin:

```powershell
python -m pip install ultralytics opencv-python
```

## Çalıştırma

Model dosyası (`bicycle_predict_model.pt`) proje klasöründe bulunmalıdır.

Fotoğraflarda tahmin için:

```powershell
python bicycle_photo_predict_test.py
```

Videoda tahmin için:

```powershell
python bicycle_video_predict_test.py
```

Video sonucu `result_bicycle_test1.mp4` adıyla oluşturulur.
