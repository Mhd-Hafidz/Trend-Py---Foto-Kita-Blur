import cv2
import mediapipe as mp

# MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    max_num_hands=10,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)


def finger_up(hand_landmarks):
    tip = [4, 8, 12, 16, 20]
    pip = [3, 6, 10, 14, 18]

    finger = []

    # Thumb
    finger.append(
        hand_landmarks.landmark[4].x <
        hand_landmarks.landmark[3].x
    )

    # Index sampai Pinky
    for t, p in zip(tip[1:], pip[1:]):
        finger.append(
            hand_landmarks.landmark[t].y <
            hand_landmarks.landmark[p].y
        )

    return finger


while True:

    success, frame = cap.read()

    if not success:
        break

    frame = cv2.flip(frame, 1)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    blur = False

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            mp_draw.draw_landmarks(
                frame,
                hand,
                mp_hands.HAND_CONNECTIONS
            )

            finger = finger_up(hand)

            # Peace Gesture
            if (
                finger[1] and
                finger[2] and
                not finger[3] and
                not finger[4]
            ):
                blur = True

    if blur:
        frame = cv2.GaussianBlur(frame, (55, 55), 30)

        # cv2.putText(
        #     frame,
        #     "PEACE DETECTED",
        #     (20, 50),
        #     cv2.FONT_HERSHEY_SIMPLEX,
        #     1,
        #     (0, 255, 0),
        #     3
        # )

    cv2.imshow("Peace Blur", frame)

    # Keluar jika menekan ESC atau Q
    key = cv2.waitKey(1) & 0xFF

    if key == 27 or key == ord("q"):
        break

    # Keluar jika jendela ditutup
    if cv2.getWindowProperty("Peace Blur", cv2.WND_PROP_VISIBLE) < 1:
        break

cap.release()
cv2.destroyAllWindows()