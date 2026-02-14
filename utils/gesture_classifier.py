import math

class GestureClassifier:
    def __init__(self):
        # Tip IDs for Thumb, Index, Middle, Ring, Pinky
        self.tip_ids = [4, 8, 12, 16, 20]

    def get_fingers_status(self, lm_list):
        """
        Returns a list of 5 integers (0 or 1) representing if fingers are open.
        """
        fingers = []
        if not lm_list:
            return [0, 0, 0, 0, 0]

        # 1. Thumb: Check if tip is to the right/left of the knuckle depending on hand side
        # A simpler robust check for thumb: Is the tip further from the pinky base (17) than the IP joint (3)?
        # Calculate distance ThumbTip(4) to PinkyBase(17) vs ThumbIP(3) to PinkyBase(17)
        def dist(p1_idx, p2_idx):
            x1, y1 = lm_list[p1_idx][1], lm_list[p1_idx][2]
            x2, y2 = lm_list[p2_idx][1], lm_list[p2_idx][2]
            return math.hypot(x2 - x1, y2 - y1)

        if dist(4, 17) > dist(3, 17):
            fingers.append(1) # Open
        else:
            fingers.append(0) # Closed

        # 2. Fingers: Check if Tip is further from Wrist(0) than PIP(n-2)
        # This works regardless of hand orientation (up/down) better than just y-check
        for tip_id in [8, 12, 16, 20]:
            if dist(tip_id, 0) > dist(tip_id - 2, 0):
                fingers.append(1) # Open
            else:
                fingers.append(0) # Closed

        return fingers

    def detect_gesture(self, lm_list, fingers_status):
        """
        Classifies the gesture based on fingers status and specific distances.
        """
        if not lm_list:
            return "NONE"

        # Helper for Euclidian distance
        def dist(p1_idx, p2_idx):
            x1, y1 = lm_list[p1_idx][1], lm_list[p1_idx][2]
            x2, y2 = lm_list[p2_idx][1], lm_list[p2_idx][2]
            return math.hypot(x2 - x1, y2 - y1)

        # Index and Middle Tip Distance
        dist_index_mid = dist(8, 12)
        
        # TIGER: Index & Middle UP, Ring & Pinky DOWN.
        # Strict check: Ring and Pinky must be firmly closed.
        if fingers_status[1] == 1 and fingers_status[2] == 1:
            if fingers_status[3] == 0 and fingers_status[4] == 0:
                # Check if Index and Middle are somewhat close (Tiger Seal)
                # But Peace sign is also these fingers. 
                # Tiger = Touching (small distance). Peace = Apart.
                if dist_index_mid < 60: 
                     return "TIGER"
                elif dist_index_mid > 70: # Ensure they are clearly separated
                     return "PEACE"

        # FIST: All 4 main fingers CLOSED. Thumb can be whatever (usually closed/crossed).
        # We ignore thumb for Fist reliability as it varies.
        if fingers_status[1] == 0 and fingers_status[2] == 0 and fingers_status[3] == 0 and fingers_status[4] == 0:
            return "FIST"

        # PALM: All 5 fingers OPEN (or at least 4 main ones)
        # Strict: All 5 must be open.
        if sum(fingers_status) == 5:
            # Check spread? Optional.
            return "PALM"
        
        # If thumb is closed but others open, still count as PALM for ease?
        # Maybe "4 fingers open" is enough for Rasengan if thumb glitches.
        if sum(fingers_status[1:]) == 4:
             return "PALM"

        return "NONE"
