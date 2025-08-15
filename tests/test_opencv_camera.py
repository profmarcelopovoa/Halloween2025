import cv2, time

cap = cv2.VideoCapture(0)  # tente 1 ou 2 se tiver múltiplas câmeras
if not cap.isOpened():
    raise RuntimeError("Não foi possível abrir a câmera. Tente outro índice (1, 2) ou verifique permissões.")

prev = time.time()
frames = 0
fps = 0.0

while True:
    ok, frame = cap.read()
    if not ok:
        print("Falha ao ler da câmera.")
        break

    frames += 1
    now = time.time()
    if now - prev >= 1.0:
        fps = frames / (now - prev)
        prev = now
        frames = 0

    cv2.putText(frame, f"FPS: {fps:.1f}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
    cv2.imshow("OpenCV - Pressione 'q' para sair", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
