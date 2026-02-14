import cv2
import mediapipe as mp
import time
import os

# Import the new tasks API
try:
    from mediapipe.tasks import python
    from mediapipe.tasks.python import vision
except ImportError:
    print("Error: Could not import mediapipe.tasks. Ensure mediapipe is installed correctly.")

class HandTracker:
    def __init__(self, model_path='py_naruto_hands/hand_landmarker.task', num_hands=2, detection_con=0.5, track_con=0.5):
        self.mode = False # Video mode implied
        self.max_hands = num_hands
        self.detection_con = detection_con
        self.track_con = track_con
        
        # Verify model exists
        if not os.path.exists(model_path):
            print(f"Warning: Model file not found at {model_path}. Please download it.")

        # Create HandLandmarkerOptions
        base_options = python.BaseOptions(model_asset_path=model_path)
        options = vision.HandLandmarkerOptions(
            base_options=base_options,
            num_hands=self.max_hands,
            min_hand_detection_confidence=self.detection_con,
            min_hand_presence_confidence=self.detection_con,
            min_tracking_confidence=self.track_con,
            running_mode=vision.RunningMode.VIDEO)
        
        self.landmarker = vision.HandLandmarker.create_from_options(options)
        self.results = None
        self.last_timestamp = 0

        # Define connections for manual drawing
        self.HAND_CONNECTIONS = [
            (0, 1), (1, 2), (2, 3), (3, 4),
            (0, 5), (5, 6), (6, 7), (7, 8),
            (5, 9), (9, 10), (10, 11), (11, 12),
            (9, 13), (13, 14), (14, 15), (15, 16),
            (13, 17), (0, 17), (17, 18), (18, 19), (19, 20)
        ]

    def find_hands(self, img, draw=True):
        """
        Processes the image to find hands and optionally draws landmarks.
        """
        # Convert to MP Image
        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img_rgb)
        
        # Determine timestamp
        timestamp_ms = int(time.time() * 1000)
        if timestamp_ms <= self.last_timestamp:
            timestamp_ms = self.last_timestamp + 1
        self.last_timestamp = timestamp_ms
        
        # Detect
        self.results = self.landmarker.detect_for_video(mp_image, timestamp_ms)

        if self.results.hand_landmarks:
            for hand_lms in self.results.hand_landmarks:
                if draw:
                    self.draw_landmarks(img, hand_lms)
        return img

    def draw_landmarks(self, img, hand_lms):
        """
        Custom function to draw landmarks since mp.solutions.drawing_utils is broken.
        """
        h, w, c = img.shape
        # Convert normalized landmarks to pixel coordinates
        px_lms = []
        for lm in hand_lms:
            cx, cy = int(lm.x * w), int(lm.y * h)
            px_lms.append((cx, cy))
            
        # Draw connections
        for start_idx, end_idx in self.HAND_CONNECTIONS:
            if start_idx < len(px_lms) and end_idx < len(px_lms):
                cv2.line(img, px_lms[start_idx], px_lms[end_idx], (255, 255, 255), 2)
        
        # Draw points
        for (cx, cy) in px_lms:
             cv2.circle(img, (cx, cy), 4, (0, 0, 255), -1)

    def find_positions(self, img, hand_no=0, draw=True):
        """
        Returns a list of landmarks for a specific hand in format [[id, cx, cy], ...]
        """
        lm_list = []
        if self.results and self.results.hand_landmarks:
            if hand_no < len(self.results.hand_landmarks):
                my_hand = self.results.hand_landmarks[hand_no]
                h, w, c = img.shape
                for id_lm, lm in enumerate(my_hand):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append([id_lm, cx, cy])
                    if draw:
                        cv2.circle(img, (cx, cy), 5, (255, 0, 255), cv2.FILLED)
        return lm_list

    def get_num_hands(self):
        if self.results and self.results.hand_landmarks:
            return len(self.results.hand_landmarks)
        return 0
