import cv2


def draw_analysis(image, points, result):
    """Görselin üzerine bacak segmentlerini ve ölçüm özetini çizer."""
    output = image.copy()

    left_color = (0, 200, 0)     # Sol bacak (yeşil)
    right_color = (255, 140, 0)  # Sağ bacak (mavi)
    point_color = (0, 0, 255)    # Eklem noktaları (kırmızı)

    cv2.line(output, points["left_hip"], points["left_knee"], left_color, 3)
    cv2.line(output, points["left_knee"], points["left_ankle"], left_color, 3)

    cv2.line(output, points["right_hip"], points["right_knee"], right_color, 3)
    cv2.line(output, points["right_knee"], points["right_ankle"], right_color, 3)

    for pt in points.values():
        cv2.circle(output, pt, 6, point_color, -1)

    overlay = output.copy()
    cv2.rectangle(overlay, (10, 10), (420, 130), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.6, output, 0.4, 0, output)

    lines = [
        f"Sol Bacak : {result['left_length_px']} px",
        f"Sag Bacak : {result['right_length_px']} px",
        f"Fark      : %{result['diff_percent']} ({result['diff_px']} px)",
        f"Sonuc     : {result['status']}",
    ]

    for i, text in enumerate(lines):
        y = 35 + i * 26
        cv2.putText(
            output,
            text,
            (20, y),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
        )

    return output