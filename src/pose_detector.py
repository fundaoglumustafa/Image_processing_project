import os
import urllib.request
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

MODEL_URL = (
    "https://storage.googleapis.com/mediapipe-models/pose_landmarker/"
    "pose_landmarker_lite/float16/latest/pose_landmarker_lite.task"
)
DEFAULT_MODEL_PATH = os.path.join("models", "pose_landmarker_lite.task")


class PoseDetector:
    # MediaPipe Pose eklem indeksleri
    LANDMARK_IDS = {
        "left_hip": 23,
        "right_hip": 24,
        "left_knee": 25,
        "right_knee": 26,
        "left_ankle": 27,
        "right_ankle": 28,
    }

    def __init__(self, model_path=DEFAULT_MODEL_PATH, min_detection_confidence=0.5):
        self._ensure_model_exists(model_path)

        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.PoseLandmarkerOptions(
            base_options=base_options,
            running_mode=vision.RunningMode.IMAGE,
            num_poses=1,
            min_pose_detection_confidence=min_detection_confidence,
        )
        self.detector = vision.PoseLandmarker.create_from_options(options)

    def _ensure_model_exists(self, model_path):
        if not os.path.exists(model_path):
            os.makedirs(os.path.dirname(model_path), exist_ok=True)
            print("Pose modeli indiriliyor (sadece ilk calistirmada)...")
            urllib.request.urlretrieve(MODEL_URL, model_path)
            print(f"Model kaydedildi: {model_path}")

    def detect_landmarks(self, image, min_visibility=0.5):
        """Görselden bacak eklem noktalarının (x, y) piksel koordinatlarını döndürür."""
        height, width, _ = image.shape
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_image)

        results = self.detector.detect(mp_image)
        if not results.pose_landmarks:
            return None

        landmarks = results.pose_landmarks[0]
        points = {}

        for name, idx in self.LANDMARK_IDS.items():
            lm = landmarks[idx]
            if lm.visibility is not None and lm.visibility < min_visibility:
                return None
            points[name] = (int(lm.x * width), int(lm.y * height))

        return points

    def close(self):
        self.detector.close()