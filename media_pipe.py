from mediapipe.tasks.python import BaseOptions, vision
from mediapipe.tasks.python.vision import HandLandmarkerResult
import mediapipe as mp


class handmarker:
    def __int__(self):
        self.baseOptions = BaseOptions()
        self.landmarker = vision.HandLandmarker()
        self.handLandmarkerOptions = vision.HandLandmarkerOptions()
        self.visionRunningMode = vision.RunningMode()

    def create_handMarker(self):

        def on_result(
            result: HandLandmarkerResult,
            output_image: mp.Image,
            timestamp_ms: int,
        ):
            print(f"Detected {len(result.hand_landmarks)} hand(s) at {timestamp_ms} ms")

        options = self.handLandmarkerOptions(
            base_options=BaseOptions(model_asset_path="hand_landmarker.task"),
            running_mode=self.visionRunningMode.LIVE_STREAM,
            num_hands=2,
            result_callback=on_result,
        )


with HandLandmarker.create_from_options(options) as landmarker:
    # Async: automatically drops incoming camera frames when busy so results stay current
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    landmarker.detect_async(mp_image, timestamp_ms)
