import cv2
import mediapipe as mp
import numpy as np

# ---------------- Camera ----------------
cap = cv2.VideoCapture(0)

# ---------------- MediaPipe ----------------
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1)
mp_draw = mp.solutions.drawing_utils

# ---------------- Canvas ----------------
canvas = None
prev_x, prev_y = None, None

# Drawing settings
draw_color = (255, 0, 255)   # Purple (BGR)
brush_thickness = 5
eraser_thickness = 40
eraser_mode = False

# ---------------- Color Buttons (BGR) ----------------
# (x1, y1, x2, y2, color_name, color_value)
buttons = [
    (20, 20, 120, 80, "BLUE",   (255, 0, 0)),
    (140, 20, 240, 80, "GREEN", (0, 255, 0)),
    (260, 20, 360, 80, "RED",   (0, 0, 255)),
    (380, 20, 500, 80, "ERASE", None),
]

def finger_up(tip, pip):
    return tip.y < pip.y

# ---------------- Main Loop ----------------
while True:
    success, frame = cap.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    # Draw UI buttons
    for x1, y1, x2, y2, name, color in buttons:
        if name == "ERASE":
            cv2.rectangle(frame, (x1, y1), (x2, y2), (200, 200, 200), -1)
            cv2.putText(frame, "ERASER", (x1 + 10, y2 - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 0), 2)
        else:
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, -1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand in result.multi_hand_landmarks:
            lm = hand.landmark
            h, w, _ = frame.shape

            x = int(lm[8].x * w)
            y = int(lm[8].y * h)

            index_up = finger_up(lm[8], lm[6])
            middle_up = finger_up(lm[12], lm[10])
            ring_up = finger_up(lm[16], lm[14])
            pinky_up = finger_up(lm[20], lm[18])

            # ✊ Clear screen (fist)
            if not index_up and not middle_up and not ring_up and not pinky_up:
                canvas = np.zeros_like(frame)
                prev_x, prev_y = None, None

            # ✌️ Selection mode
            elif index_up and middle_up:
                for x1, y1, x2, y2, name, color in buttons:
                    if x1 < x < x2 and y1 < y < y2:
                        if name == "ERASE":
                            eraser_mode = True
                        else:
                            draw_color = color
                            eraser_mode = False
                prev_x, prev_y = None, None

            # ☝️ Draw mode
            elif index_up and not middle_up:
                if prev_x is not None:
                    if eraser_mode:
                        cv2.line(canvas, (prev_x, prev_y), (x, y),
                                 (0, 0, 0), eraser_thickness)
                    else:
                        cv2.line(canvas, (prev_x, prev_y), (x, y),
                                 draw_color, brush_thickness)
                prev_x, prev_y = x, y

            else:
                prev_x, prev_y = None, None

            mp_draw.draw_landmarks(frame, hand, mp_hands.HAND_CONNECTIONS)

    output = cv2.add(frame, canvas)
    cv2.imshow("AirCanvas", output)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
