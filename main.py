import cv2
import time
import os
from utils.hand_tracker import HandTracker
from utils.gesture_classifier import GestureClassifier
from utils.jutsu_effects import JutsuEffects
from utils.sound_manager import SoundManager

def main():
    # 1. Setup Webcam
    cap = cv2.VideoCapture(0)
    cap.set(3, 1280) # Width
    cap.set(4, 720)  # Height

    # Check if model file exists
    model_path = os.path.join("py_naruto_hands", "hand_landmarker.task")
    if not os.path.exists(model_path):
        # Fallback to current dir if running from inside folder
        if os.path.exists("hand_landmarker.task"):
            model_path = "hand_landmarker.task"
        else:
            print(f"Error: Model file '{model_path}' not found. Please download it or run from project root.")
            return

    # 2. Initialize Modules
    try:
        tracker = HandTracker(model_path=model_path, num_hands=2, detection_con=0.5)
    except Exception as e:
        print(f"Failed to initialize HandTracker with Tasks API: {e}")
        return

    classifier = GestureClassifier()
    effects = JutsuEffects()
    # Initialize Sound (May take a moment to generate TTS)
    try:
        sound = SoundManager()
    except Exception as e:
        print(f"Warning: Sound system failed to initialize: {e}")
        sound = None

    print("Naruto Jutsu System Started... Press 'q' to exit.")

    while True:
        success, img = cap.read()
        if not success:
            print("Failed to capture image")
            break

        # Flip image for mirror effect
        img = cv2.flip(img, 1)

        # 3. Find Hands
        try:
            img = tracker.find_hands(img)
            lm_list = tracker.find_positions(img, draw=False)
        except Exception as e:
            # Catch transient tracking errors
            print(f"Tracking error: {e}")
            lm_list = []

        if len(lm_list) != 0:
            # 4. Classify Gesture
            # We usually use the first hand detected for single-hand signs
            fingers = classifier.get_fingers_status(lm_list)
            gesture = classifier.detect_gesture(lm_list, fingers)

            # Debug Info
            cv2.putText(img, f"Gesture: {gesture}", (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            
            # 5. Apply Effects & Sound
            try:
                # Some effects reverse the image (Shadow Clone), so we capture the return
                img = effects.apply_effect(img, gesture, lm_list)
                
                # Trigger Sound if a gesture is active (not NONE/UNKNOWN)
                if sound and gesture not in ["NONE", "UNKNOWN"]:
                     sound.play(gesture)
                     
            except Exception as e:
                print(f"Effect error: {e}")

        # 6. Draw Instructions Panel
        try:
             effects.draw_ui(img)
        except Exception as e:
             pass

        # 7. Display
        cv2.imshow("Naruto Hand Signs", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
