import os
import cv2

from src.pose_detector import PoseDetector
from src.leg_calculator import calculate_leg_lengths
from src.visualizer import draw_analysis

IMAGE_PATH = "data/sample_images/test.jpg"
OUTPUT_DIR = "output"


def main():
    if not os.path.exists(IMAGE_PATH):
        print(f"Hata: '{IMAGE_PATH}' bulunamadı. Lütfen bir test fotoğrafı ekleyin.")
        return

    image = cv2.imread(IMAGE_PATH)
    if image is None:
        print(f"Hata: '{IMAGE_PATH}' okunamadı.")
        return

    detector = PoseDetector()
    points = detector.detect_landmarks(image)
    detector.close()

    if points is None:
        print("Hata: Görselde tüm bacak eklemleri (kalça, diz, bilek) tespit edilemedi.")
        return

    result = calculate_leg_lengths(points, threshold_percent=2.0)
    output_image = draw_analysis(image, points, result)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    output_path = os.path.join(OUTPUT_DIR, "sonuc_" + os.path.basename(IMAGE_PATH))
    cv2.imwrite(output_path, output_image)

    print("--- Analiz Sonucu ---")
    print(f"Sol Bacak : {result['left_length_px']} px")
    print(f"Sağ Bacak : {result['right_length_px']} px")
    print(f"Fark      : %{result['diff_percent']} ({result['diff_px']} px)")
    print(f"Durum     : {result['status']}")
    print(f"Çıktı kaydedildi: {output_path}")


if __name__ == "__main__":
    main()