import cv2
import mediapipe as mp

mp_drawing = mp.solutions.drawing_utils
mp_drawing_styles = mp.solutions.drawing_styles
mp_pose = mp.solutions.pose

# Windows'ta kameranızın sorunsuz açıldığı DSHOW sürücüsüyle webcam başlat
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

with mp_pose.Pose(
    static_image_mode=False,
    model_complexity=1,
    smooth_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5) as pose:

  while cap.isOpened():
    success, image = cap.read()
    if not success:
      print("Kameradan görüntü alınamadı.")
      break

    # Performans için görüntüyü yazılmaz yap ve RGB'ye çevir
    image.flags.writeable = False
    image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(image)

    # Çizim için tekrar BGR'ye döndür
    image.flags.writeable = True
    image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

    if results.pose_landmarks:
      # 1. Görseldeki resmi MediaPipe BlazePose stilini çiz:
      # Noktalar sağ/sol tarafına göre turuncu ve turkuaz, çizgiler beyaz
      mp_drawing.draw_landmarks(
          image=image,
          landmark_list=results.pose_landmarks,
          connections=mp_pose.POSE_CONNECTIONS,
          landmark_drawing_spec=mp_drawing_styles.get_default_pose_landmarks_style(),
          connection_drawing_spec=mp_drawing.DrawingSpec(
              color=(255, 255, 255), thickness=2
          ),
      )

      # 2. Sadece Sağ Omuz (İndeks: 12) koordinatını al ve terminale yazdır
      sag_omuz = results.pose_landmarks.landmark[
          mp_pose.PoseLandmark.RIGHT_SHOULDER
      ]
      h, w, _ = image.shape
      px, py = int(sag_omuz.x * w), int(sag_omuz.y * h)

      print(
          f"\rSağ Omuz (ID:12) -> X: {sag_omuz.x:.4f} | Y: {sag_omuz.y:.4f} | Z:"
          f" {sag_omuz.z:.4f} | Piksel: ({px}, {py})   ",
          end="",
          flush=True,
      )

    # Ayna modunda ekranda göster
    cv2.imshow("MediaPipe BlazePose", cv2.flip(image, 1))

    # Çıkmak için 'q' veya 'ESC' tuşuna basın
    if cv2.waitKey(5) & 0xFF in [27, ord("q")]:
      break

cap.release()
cv2.destroyAllWindows()