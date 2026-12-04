import cv2
import mediapipe as mp


mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.7)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

while True:
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(imgRGB)

    message = "No Sign Detected"


    if results.multi_hand_landmarks:
        for handLms in results.multi_hand_landmarks:
            # Haath par dots aur lines draw karna
            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)
            
            # Har finger ke coordinates (x, y) nikalna
            lmList = []
            for id, lm in enumerate(handLms.landmark):
                h, w, c = img.shape
                cx, cy = int(lm.x * w), int(lm.y * h)
                lmList.append([id, cx, cy])
            
        
            if len(lmList) != 0:
                fingers = []
                
                # Thumb check
                if lmList[4][1] < lmList[3][1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                
            
                tipIds = [8, 12, 16, 20]
                for id in tipIds:
                    if lmList[id][2] < lmList[id - 2][2]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                        
                totalFingers = fingers.count(1)
                
                # Translation Logic
                if totalFingers == 5:
                    message = "HELLO (5 fingers)"
                elif totalFingers == 0:
                    message = "STOP (Fist)"
                elif totalFingers == 2 and fingers[1] == 1 and fingers[2] == 1:
                    message = "PEACE / V (2 fingers)"
                else:
                    message = "WAITING..."

    cv2.rectangle(img, (20, 20), (450, 100), (0, 0, 0), cv2.FILLED)
    cv2.putText(img, f'Sign: {message}', (30, 70), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

    cv2.imshow("AI Sign Language Translator", img)
    

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()