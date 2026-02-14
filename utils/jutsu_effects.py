import cv2
import numpy as np
import random

class JutsuEffects:
    def __init__(self):
        pass

    def _apply_glow(self, img, canvas, blur_amount=55):
        """
        Adds the drawn canvas to the image with a glow effect.
        """
        # 1. Blur the canvas to create the glow
        glow = cv2.GaussianBlur(canvas, (blur_amount, blur_amount), 0)
        
        # 2. Additive Blending: Image + Canvas + Glow
        # We use cv2.add to clamp values at 255 (saturation/light effect)
        img = cv2.add(img, canvas)
        img = cv2.add(img, glow)
        return img

    def draw_rasengan(self, img, cx, cy, size=180):
        """ Realistic Rasengan: Light Blue/Cyan Swirls """
        h, w, c = img.shape
        canvas = np.zeros((h, w, c), dtype=np.uint8)

        # 1. Outer Swirls (Light Cyan / White) - Lighter than before
        cv2.circle(canvas, (cx, cy), size, (255, 200, 100), 2) # BGR: Light Blue
        
        # 2. Inner Energy (Cyan)
        cv2.circle(canvas, (cx, cy), int(size*0.7), (255, 255, 200), -1) 
        
        # 3. Core (White)
        cv2.circle(canvas, (cx, cy), int(size*0.4), (255, 255, 255), -1)
        
        # 4. Dynamic Shell
        for _ in range(6):
            angle = random.randint(0, 360)
            length = random.randint(size-20, size+20)
            end_x = int(cx + length * np.cos(np.radians(angle)))
            end_y = int(cy + length * np.sin(np.radians(angle)))
            cv2.line(canvas, (cx, cy), (end_x, end_y), (255, 255, 220), 4)

        return self._apply_glow(img, canvas, blur_amount=75)

    def _draw_anime_text(self, img, text, subtext=""):
        """ Helper to draw centered anime-style text """
        h, w, c = img.shape
        cx, cy = w // 2, h - 50 # Bottom center
        
        # Main Text
        font = cv2.FONT_HERSHEY_TRIPLEX
        scale = 2
        thickness = 3
        color = (255, 255, 255)
        outline = (0, 0, 0)
        
        size, _ = cv2.getTextSize(text, font, scale, thickness)
        tx, ty = cx - size[0]//2, cy
        
        cv2.putText(img, text, (tx, ty), font, scale, outline, thickness+5) # Outline
        cv2.putText(img, text, (tx, ty), font, scale, color, thickness)     # Main
        
        # Subtext (Japanese/Subtitle style)
        if subtext:
             scale_sub = 1
             size_sub, _ = cv2.getTextSize(subtext, font, scale_sub, 2)
             cv2.putText(img, subtext, (cx - size_sub[0]//2, cy + 40), font, scale_sub, (200, 200, 200), 1)

    def draw_fireball(self, img, cx, cy, size=220):
        """ Realistic Fireball: Layered Red/Orange/Yellow with randomized flame edges """
        h, w, c = img.shape
        canvas = np.zeros((h, w, c), dtype=np.uint8)

        # 1. Main Body (Deep Red) - Big soft glow
        cv2.circle(canvas, (cx, cy), size, (0, 0, 180), -1)
        
        # 2. Middle Body (Orange)
        cv2.circle(canvas, (cx, cy), int(size*0.75), (0, 140, 255), -1)
        
        # 3. Core (Yellow/White hot)
        cv2.circle(canvas, (cx, cy), int(size*0.4), (0, 255, 255), -1)

        # 4. Flame Tendrils (Random circles moving up/out)
        for _ in range(8):
            offset_x = random.randint(-int(size*0.5), int(size*0.5))
            offset_y = random.randint(-int(size*0.8), -int(size*0.2)) # Flames go up
            rad = random.randint(20, 60)
            cv2.circle(canvas, (cx+offset_x, cy+offset_y), rad, (0, 100, 255), -1)

        # Draw Text on the main image, not the glow canvas
        self._draw_anime_text(img, "KATON: FIREBALL!", "Goukakyuu no Jutsu")
        
        return self._apply_glow(img, canvas, blur_amount=95)

    def draw_chidori(self, img, cx, cy, size=240):
        """ Realistic Chidori: DEEP BLUE Lightning, massive size """
        h, w, c = img.shape
        canvas = np.zeros((h, w, c), dtype=np.uint8)

        # 1. Core Glow (Blue-White)
        cv2.circle(canvas, (cx, cy), int(size*0.3), (255, 200, 150), -1)

        # 2. Main Bolts - DEEP ELECTRIC BLUE (255, 50, 0)
        for _ in range(16): # More bolts
            # Start near center, go outward randomly
            start_x, start_y = cx, cy
            for _ in range(4): # Longer bolts
                len_segment = random.randint(30, 80)
                angle = random.randint(0, 360)
                end_x = int(start_x + len_segment * np.cos(np.radians(angle)))
                end_y = int(start_y + len_segment * np.sin(np.radians(angle)))
                
                # Draw Bolt - Deep Blue
                cv2.line(canvas, (start_x, start_y), (end_x, end_y), (255, 100, 50), 5)
                # Thin White Core for lightning look
                cv2.line(canvas, (start_x, start_y), (end_x, end_y), (255, 255, 255), 1)
                
                start_x, start_y = end_x, end_y # Continue bolt

        # 3. Sparks (Dots) - Blue
        for _ in range(15):
            sx = cx + random.randint(-size, size)
            sy = cy + random.randint(-size, size)
            cv2.circle(canvas, (sx, sy), 4, (255, 50, 50), -1)

        self._draw_anime_text(img, "CHIDORI!", "Lightning Blade")

        return self._apply_glow(img, canvas, blur_amount=55)

    def draw_shadow_clone(self, img):
        """ 
        10x10 Grid Tiling (unchanged logic, just re-implemented for class integrity)
        """
        h, w, c = img.shape
        small_img = cv2.resize(img, (w // 10, h // 10))
        canvas = np.zeros((h, w, c), dtype=np.uint8)
        
        for i in range(10):
            for j in range(10):
                start_y = i * (h // 10)
                start_x = j * (w // 10)
                end_y = min(start_y + small_img.shape[0], h)
                end_x = min(start_x + small_img.shape[1], w)
                canvas[start_y:end_y, start_x:end_x] = small_img[:end_y-start_y, :end_x-start_x]
        
        cv2.putText(canvas, "MULTI SHADOW CLONE JUTSU!", (50, h//2), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 5)
        cv2.putText(canvas, "MULTI SHADOW CLONE JUTSU!", (50, h//2), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 2)
        return canvas

    def apply_effect(self, img, gesture, lm_list):
        if not lm_list:
            return img
        
        wrist = lm_list[0]
        middle_mcp = lm_list[9]
        cx, cy = (wrist[1] + middle_mcp[1]) // 2, (wrist[2] + middle_mcp[2]) // 2

        if gesture == "TIGER":
            return self.draw_fireball(img, cx, cy)
        elif gesture == "PALM":
            return self.draw_rasengan(img, cx, cy)
        elif gesture == "FIST":
            return self.draw_chidori(img, cx, cy)
        elif gesture == "PEACE":
            return self.draw_shadow_clone(img)

        return img

    def draw_ui(self, img):
        """ Instructions UI (unchanged) """
        h, w, c = img.shape
        cv2.rectangle(img, (0, 0), (320, 260), (0, 0, 0), cv2.FILLED)
        cv2.rectangle(img, (0, 0), (320, 260), (255, 100, 0), 2)
        cv2.putText(img, "NINJA SCROLL", (20, 30), cv2.FONT_HERSHEY_COMPLEX, 0.8, (255, 255, 255), 2)

        def draw_hand_icon(x, y, type):
            cv2.rectangle(img, (x, y), (x+20, y+20), (200, 200, 200), -1)
            if type == "TIGER":
                cv2.line(img, (x+5, y), (x+5, y-15), (200, 200, 200), 3)
                cv2.line(img, (x+15, y), (x+15, y-15), (200, 200, 200), 3)
            elif type == "PALM":
                cv2.line(img, (x+2, y), (x-5, y-10), (200, 200, 200), 2)
                cv2.line(img, (x+6, y), (x+2, y-15), (200, 200, 200), 2)
                cv2.line(img, (x+10, y), (x+10, y-18), (200, 200, 200), 2)
                cv2.line(img, (x+14, y), (x+18, y-15), (200, 200, 200), 2)
                cv2.line(img, (x+18, y+5), (x+25, y-5), (200, 200, 200), 2)
            elif type == "PEACE":
                cv2.line(img, (x+10, y), (x+2, y-15), (200, 200, 200), 3)
                cv2.line(img, (x+10, y), (x+18, y-15), (200, 200, 200), 3)
            elif type == "FIST":
                cv2.circle(img, (x+10, y+10), 12, (150, 150, 150), -1)

        draw_hand_icon(30, 70, "TIGER")
        cv2.putText(img, "Tiger Seal", (70, 70), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(img, "-> Katon (Fire)", (70, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 100, 255), 1)

        draw_hand_icon(30, 120, "PALM")
        cv2.putText(img, "Open Palm", (70, 120), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(img, "-> Rasengan", (70, 140), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 200, 0), 1)
        
        draw_hand_icon(30, 170, "PEACE")
        cv2.putText(img, "Peace Sign", (70, 170), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(img, "-> Shadow Clone", (70, 190), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (200, 200, 200), 1)

        draw_hand_icon(30, 220, "FIST")
        cv2.putText(img, "Fist", (70, 220), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
        cv2.putText(img, "-> Chidori", (70, 240), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 100), 1)
