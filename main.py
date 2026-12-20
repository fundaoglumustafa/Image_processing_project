import os
import cv2

from src.pose_detector import PoseDetector
from src.leg_calculator import calculate_leg_lengths
from src.visualizer import draw_analysis

INPUT_DIR = "data/sample_images"
OUTPUT_DIR = "output"
SUPPORTED_EXTENSIONS = (".jpg", ".jpeg", ".png")


def main():
    if not os.path.isdir(INPUT_DIR):
        print(f"Hata: '{INPUT_DIR}' klasörü bulunamadı.")
        return

    image_files = sorted(
        f for f in os.listdir(INPUT_DIR)
        if f.lower().endswith(SUPPORTED_EXTENSIONS)
    )

    if not image_files:
        print(f"Hata: '{INPUT_DIR}' içinde desteklenen görsel (.jpg/.jpeg/.png) yok.")
        return

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    detector = PoseDetector()

    try:
        for filename in image_files:
            image_path = os.path.join(INPUT_DIR, filename)
            image = cv2.imread(image_path)

            if image is None:
                print(f"[ATLANDI] {filename}: Görsel okunamadı.")
                continue

            points = detector.detect_landmarks(image)
            if points is None:
                print(f"[ATLANDI] {filename}: Bacak eklemleri tespit edilemedi.")
                continue

            result = calculate_leg_lengths(points, threshold_percent=2.0)
            output_image = draw_analysis(image, points, result)

            output_path = os.path.join(OUTPUT_DIR, f"sonuc_{filename}")
            cv2.imwrite(output_path, output_image)

            print(
                f"[TAMAM] {filename} -> "
                f"Sol: {result['left_length_px']} px | "
                f"Sağ: {result['right_length_px']} px | "
                f"Fark: %{result['diff_percent']} | "
                f"{result['status']}"
            )
    finally:
        detector.close()

    print(f"\nToplam {len(image_files)} görsel tarandı. Çıktılar '{OUTPUT_DIR}/' klasöründe.")


if __name__ == "__main__":
    main()