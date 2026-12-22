import mediapipe as mp
from mediapipe.tasks.python.vision.hand_landmarker import (
    HandLandmarker,
    HandLandmarkerOptions,
    HandLandmarkerResult,
    HandLandmarksConnections,
)
from mediapipe.tasks.python.vision.core.vision_task_running_mode import (
    VisionTaskRunningMode,
)
from mediapipe.tasks.python.core.base_options import BaseOptions
from mediapipe.tasks.python.vision import drawing_utils, drawing_styles
import numpy as np


class Handmarker:
    def __init__(self) -> None:
        self.result = None

        options = HandLandmarkerOptions(
            base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
            running_mode=VisionTaskRunningMode.LIVE_STREAM,
            num_hands=2,
            result_callback=self.on_result,
        )

        self.landmarker: HandLandmarker = HandLandmarker.create_from_options(options)

    def create_handMarker(self, rgb_frame: np.ndarray, timestamp_ms: int):
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        self.landmarker.detect_async(mp_image, timestamp_ms)

    def on_result(
        self,
        result: HandLandmarkerResult,
        output_image: mp.Image,
        timestamp_ms: int,
    ):
        self.result = result
        print(f"Detected {len(result.hand_landmarks)} hand(s) at {timestamp_ms} ms")

    def draw(
        self,
        image: np.ndarray,
    ) -> None:
        if self.result is not None:
            for hand_landmarks in self.result.hand_landmarks:
                drawing_utils.draw_landmarks(
                    image,
                    hand_landmarks,
                    HandLandmarksConnections.HAND_CONNECTIONS,
                    drawing_styles.get_default_hand_landmarks_style(),
                    drawing_styles.get_default_hand_connections_style(),
                )
