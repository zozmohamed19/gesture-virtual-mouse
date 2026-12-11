import time
import cv2
import numpy as np
import pyautogui
from cvzone.HandTrackingModule import HandDetector

CAM_WIDTH, CAM_HEIGHT = 640, 480
FRAME_MARGIN = 100
SMOOTHENING = 7
CLICK_THRESHOLD = 35
CLICK_COOLDOWN = 0.25


def main():
    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, CAM_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, CAM_HEIGHT)

    screen_w, screen_h = pyautogui.size()
    pyautogui.FAILSAFE = False

    detector = HandDetector(detectionCon=0.8, maxHands=1)
    prev_x, prev_y = 0.0, 0.0
    last_click_time = 0.0

    while cap.isOpened():
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        hands, frame = detector.findHands(frame, flipType=False)

        cv2.rectangle(
            frame,
            (FRAME_MARGIN, FRAME_MARGIN),
            (CAM_WIDTH - FRAME_MARGIN, CAM_HEIGHT - FRAME_MARGIN),
            (224, 38, 47),
            2,
        )

        if hands:
            lm_list = hands[0]["lmList"]
            fingers = detector.fingersUp(hands[0])

            index_x, index_y = lm_list[8][:2]

            # Cursor movement: index finger up, middle finger down
            if fingers[1] == 1 and fingers[2] == 0:
                target_x = np.interp(index_x, (FRAME_MARGIN, CAM_WIDTH - FRAME_MARGIN), (0, screen_w))
                target_y = np.interp(index_y, (FRAME_MARGIN, CAM_HEIGHT - FRAME_MARGIN), (0, screen_h))

                curr_x = prev_x + (target_x - prev_x) / SMOOTHENING
                curr_y = prev_y + (target_y - prev_y) / SMOOTHENING

                pyautogui.moveTo(curr_x, curr_y)
                cv2.circle(frame, (index_x, index_y), 10, (224, 38, 47), cv2.FILLED)
                prev_x, prev_y = curr_x, curr_y

            # Left click: index and middle fingers pinched together
            elif fingers[1] == 1 and fingers[2] == 1:
                distance, info, frame = detector.findDistance(lm_list[8][:2], lm_list[12][:2], frame)
                now = time.time()

                if distance < CLICK_THRESHOLD and (now - last_click_time) > CLICK_COOLDOWN:
                    cv2.circle(frame, (info[4], info[5]), 10, (0, 255, 120), cv2.FILLED)
                    pyautogui.click()
                    last_click_time = now

        cv2.imshow("Virtual Mouse", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q") or cv2.getWindowProperty("Virtual Mouse", cv2.WND_PROP_VISIBLE) < 1:
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()