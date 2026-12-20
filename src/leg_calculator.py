import numpy as np


def _distance(p1, p2):
    return float(np.linalg.norm(np.array(p1) - np.array(p2)))


def calculate_leg_lengths(points, threshold_percent=2.0):
    """
    Eklem koordinatlarından sol/sağ bacak uzunluğunu ve fark oranını hesaplar.
    threshold_percent: Bu oranın üzerindeki farklar 'kisalik suphesi' sayılır.
    """
    left_upper = _distance(points["left_hip"], points["left_knee"])
    left_lower = _distance(points["left_knee"], points["left_ankle"])
    left_total = left_upper + left_lower

    right_upper = _distance(points["right_hip"], points["right_knee"])
    right_lower = _distance(points["right_knee"], points["right_ankle"])
    right_total = right_upper + right_lower

    diff_px = abs(left_total - right_total)
    max_len = max(left_total, right_total)
    diff_percent = (diff_px / max_len) * 100 if max_len > 0 else 0.0

    if diff_percent < threshold_percent:
        shorter_leg = None
        status = "Normal (Belirgin fark yok)"
    elif left_total < right_total:
        shorter_leg = "Sol"
        status = "Sol bacakta kisalik suphesi"
    else:
        shorter_leg = "Sag"
        status = "Sag bacakta kisalik suphesi"

    return {
        "left_length_px": round(left_total, 2),
        "right_length_px": round(right_total, 2),
        "diff_px": round(diff_px, 2),
        "diff_percent": round(diff_percent, 2),
        "shorter_leg": shorter_leg,
        "status": status,
    }