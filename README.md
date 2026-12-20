# Bacak Kısalığı Tespit Sistemi

Bu proje, bir fotoğraf üzerinden insan vücudundaki eklem noktalarını tespit ederek sol ve sağ bacak uzunluklarını karşılaştıran Python tabanlı bir görüntü işleme uygulamasıdır.

## Kullanılan Teknolojiler

- **Python 3.8+**
- **OpenCV:** Görüntü okuma, kaydetme ve çizim işlemleri
- **MediaPipe Pose:** Kalça, diz ve ayak bileği eklem noktalarının (landmark) tespiti
- **NumPy:** Mesafe ve oran hesaplamaları

## Proje Yapısı

- `data/sample_images/`: Test için kullanılacak ön cephe fotoğraflar (test edeceğiniz fotoğrafı test.jpg diye kaydedin)
- `output/`: İskelet ve ölçüm sonuçları çizilmiş çıktı görselleri
- `src/pose_detector.py`: MediaPipe ile eklem noktalarını çıkarır
- `src/leg_calculator.py`: Bacak uzunluklarını ve fark oranını hesaplar
- `src/visualizer.py`: Sonuçları görsel üzerine çizer ve yazar
- `main.py`: Uygulamayı çalıştıran ana dosya

## Kurulum

1. Depoyu/klasörü bilgisayarına indir ve proje dizinine gir:
   ```bash
   cd bacak-kisaligi-tespit