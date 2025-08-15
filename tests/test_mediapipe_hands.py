import cv2
import mediapipe as mp

mp_drawing = mp.solutions.drawing_utils
mp_hands = mp.solutions.hands

def contar_dedos(hand_landmarks, handedness_label):
    # Conta dedos levantados (heurística simples). Pode variar com rotação da mão.
    # Para indicador, médio, anelar e mínimo: considera y da ponta (tip) acima do PIP.
    tips = [8, 12, 16, 20]
    pips = [6, 10, 14, 18]

    dedos = 0
    for tip, pip in zip(tips, pips):
        if hand_landmarks.landmark[tip].y < hand_landmarks.landmark[pip].y:
            dedos += 1

    # Polegar: usa eixo x relativo ao IP/MCP e a mão (Right/Left)
    thumb_tip = hand_landmarks.landmark[4].x
    thumb_ip = hand_landmarks.landmark[3].x

    if handedness_label == "Right":
        if thumb_tip < thumb_ip:  # polegar estendido (direita)
            dedos += 1
    else:  # Left
        if thumb_tip > thumb_ip:  # polegar estendido (esquerda)
            dedos += 1

    return dedos

cap = cv2.VideoCapture(0)
if not cap.isOpened():
    raise RuntimeError("Não foi possível abrir a câmera.")

with mp_hands.Hands(model_complexity=0, max_num_hands=1, min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
    while True:
        ok, frame = cap.read()
        if not ok:
            break

        frame = cv2.flip(frame, 1)  # espelhar para parecer um espelho
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        result = hands.process(rgb)

        if result.multi_hand_landmarks and result.multi_handedness:
            for hand_landmarks, handedness in zip(result.multi_hand_landmarks, result.multi_handedness):
                label = handedness.classification[0].label  # 'Right' ou 'Left'
                dedos = contar_dedos(hand_landmarks, label)

                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                cv2.putText(frame, f"{label} - Dedos: {dedos}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("MediaPipe Hands - 'q' para sair", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()
