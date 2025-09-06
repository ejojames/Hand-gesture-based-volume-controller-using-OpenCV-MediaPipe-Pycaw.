import cv2
import mediapipe as mp
import numpy as np
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

def run():
    #ediaPipe Hands
    mp_hands = mp.solutions.hands
    mp_draw = mp.solutions.drawing_utils
    hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

    #system volume control
    devices = AudioUtilities.GetSpeakers()
    interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
    volume = cast(interface, POINTER(IAudioEndpointVolume))

    vol_range = volume.GetVolumeRange()  # (min, max, increment)
    min_vol = vol_range[0]
    max_vol = vol_range[1]

    cap = cv2.VideoCapture(0)

    while True:
        success, img = cap.read()
        if not success:
            break

        img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        results = hands.process(img_rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                lm_list = []
                h, w, _ = img.shape
                for id, lm in enumerate(hand_landmarks.landmark):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    lm_list.append((id, cx, cy))

                #if landmarks detected
                if lm_list:
                    x1, y1 = lm_list[4][1], lm_list[4][2]   # Thumb tip
                    x2, y2 = lm_list[8][1], lm_list[8][2]   # Index tip

                    cv2.circle(img, (x1, y1), 8, (255, 0, 0), cv2.FILLED)
                    cv2.circle(img, (x2, y2), 8, (255, 0, 0), cv2.FILLED)
                    cv2.line(img, (x1, y1), (x2, y2), (255, 0, 255), 2)

                    # Distance between thumb and index
                    length = np.hypot(x2 - x1, y2 - y1)

                    # Map distance -> volume
                    vol = np.interp(length, [20, 200], [min_vol, max_vol])
                    volume.SetMasterVolumeLevel(vol, None)

                    # Draw volume bar
                    vol_bar = np.interp(length, [20, 200], [400, 150])
                    cv2.rectangle(img, (50, 150), (85, 400), (0, 255, 0), 2)
                    cv2.rectangle(img, (50, int(vol_bar)), (85, 400), (0, 255, 0), cv2.FILLED)

        cv2.imshow("Volume Control", img)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

run()
