# # # #
# # # # import cv2
# # # # import mediapipe as mp
# # # # import numpy as np
# # # # import time
# # # # mp_face_mesh = mp.solutions.face_mesh
# # # # face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
# # # # # ========== PERSON DETECTOR ==========
# # # # net = cv2.dnn.readNetFromCaffe(
# # # #     "MobileNetSSD_deploy.prototxt",
# # # #     "MobileNetSSD_deploy.caffemodel"
# # # # )
# # # #
# # # # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat",
# # # #            "bottle", "bus", "car", "cat", "chair", "cow", "diningtable",
# # # #            "dog", "horse", "motorbike", "person", "pottedplant", "sheep",
# # # #            "sofa", "train", "tvmonitor"]
# # # #
# # # # # ========== MEDIAPIPE POSE ==========
# # # # mp_pose = mp.solutions.pose
# # # # pose = mp_pose.Pose(min_detection_confidence=0.5)
# # # #
# # # # cap = cv2.VideoCapture(0)
# # # # student_timer = {}
# # # #
# # # # # ========== FUNCTIONS ==========
# # # # def posture_score(landmarks, w, h):
# # # #     nose = landmarks[0]
# # # #     ls = landmarks[11]
# # # #     rs = landmarks[12]
# # # #
# # # #     nose_y = nose.y * h
# # # #     shoulder_y = (ls.y + rs.y) / 2 * h
# # # #
# # # #     return nose_y - shoulder_y
# # # #
# # # # # ========== MAIN LOOP ==========
# # # # while cap.isOpened():
# # # #     ret, frame = cap.read()
# # # #     if not ret:
# # # #         break
# # # #
# # # #     h, w = frame.shape[:2]
# # # #     blob = cv2.dnn.blobFromImage(frame, 0.007843, (300,300), 127.5)
# # # #     net.setInput(blob)
# # # #     detections = net.forward()
# # # #
# # # #     for i in range(detections.shape[2]):
# # # #         conf = detections[0,0,i,2]
# # # #         idx = int(detections[0,0,i,1])
# # # #
# # # #         if conf > 0.5 and CLASSES[idx] == "person":
# # # #             box = detections[0,0,i,3:7] * np.array([w,h,w,h])
# # # #             x1,y1,x2,y2 = box.astype(int)
# # # #
# # # #             person = frame[y1:y2, x1:x2]
# # # #             if person.size == 0:
# # # #                 continue
# # # #
# # # #
# # # #             status="Normal"
# # # #             # ===================================
# # # #
# # # #
# # # #
# # # #             image = person
# # # #             image = cv2.cvtColor(cv2.flip(image, 1), cv2.COLOR_BGR2RGB)
# # # #             cv2.imwrite("sampleeee1.png", image)
# # # #             pid = x1 // 200
# # # #             student_timer.setdefault(pid, 0)
# # # #             # To improve performance
# # # #             image.flags.writeable = False
# # # #
# # # #             # Get the result
# # # #             results = face_mesh.process(image)
# # # #
# # # #             # To improve performance
# # # #             image.flags.writeable = True
# # # #
# # # #             # Convert the color space from RGB to BGR
# # # #             image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
# # # #
# # # #             img_h, img_w, img_c = image.shape
# # # #             face_3d = []
# # # #             face_2d = []
# # # #
# # # #             if results.multi_face_landmarks:
# # # #                 print(len(results.multi_face_landmarks))
# # # #
# # # #                 for face_landmarks in results.multi_face_landmarks:
# # # #
# # # #                     for idx, lm in enumerate(face_landmarks.landmark):
# # # #                         if idx == 33 or idx == 263 or idx == 1 or idx == 61 or idx == 291 or idx == 199:
# # # #                             if idx == 1:
# # # #                                 nose_2d = (lm.x * img_w, lm.y * img_h)
# # # #                                 nose_3d = (lm.x * img_w, lm.y * img_h, lm.z * 8000)
# # # #
# # # #                             x, y = int(lm.x * img_w), int(lm.y * img_h)
# # # #
# # # #                             # Get the 2D Coordinates
# # # #                             face_2d.append([x, y])
# # # #
# # # #                             # Get the 3D Coordinates
# # # #                             face_3d.append([x, y, lm.z])
# # # #
# # # #                             # Convert it to the NumPy array
# # # #                     face_2d = np.array(face_2d, dtype=np.float64)
# # # #
# # # #                     # Convert it to the NumPy array
# # # #                     face_3d = np.array(face_3d, dtype=np.float64)
# # # #
# # # #                     # The camera matrix
# # # #                     focal_length = 1 * img_w
# # # #
# # # #                     cam_matrix = np.array([[focal_length, 0, img_h / 2],
# # # #                                            [0, focal_length, img_w / 2],
# # # #                                            [0, 0, 1]])
# # # #
# # # #                     # The Distance Matrix
# # # #                     dist_matrix = np.zeros((4, 1), dtype=np.float64)
# # # #
# # # #                     # Solve PnP
# # # #                     success, rot_vec, trans_vec = cv2.solvePnP(face_3d, face_2d, cam_matrix, dist_matrix)
# # # #
# # # #                     # Get rotational matrix
# # # #                     rmat, jac = cv2.Rodrigues(rot_vec)
# # # #
# # # #                     # Get angles
# # # #                     angles, mtxR, mtxQ, Qx, Qy, Qz = cv2.RQDecomp3x3(rmat)
# # # #
# # # #                     # Get the y rotation degree
# # # #                     x = angles[0] * 360
# # # #                     y = angles[1] * 360
# # # #                     # print(y)
# # # #                     # See where the user's head tilting
# # # #
# # # #                     print(y, x)
# # # #
# # # #                     if y < -10:
# # # #
# # # #
# # # #                         text = "Looking Left"
# # # #                     elif y > 5:
# # # #
# # # #
# # # #                         text = "Looking Right"
# # # #                     elif x < -5:
# # # #
# # # #
# # # #                         text = "Looking Down"
# # # #                     else:
# # # #
# # # #                         text = "Forward"
# # # #                     print(text, "======================================")
# # # #
# # # #
# # # #
# # # #
# # # #
# # # #
# # # #
# # # #             # ======================================
# # # #             color = (0,0,255) if status != "Normal" else (0,255,0)
# # # #             cv2.rectangle(frame, (x1,y1), (x2,y2), color, 2)
# # # #             cv2.putText(frame, f"Student {pid}: {text}",
# # # #                         (x1,y1-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 2)
# # # #
# # # #     cv2.imshow("Exam Hall Monitoring", frame)
# # # #     if cv2.waitKey(1) & 0xFF == 27:
# # # #         break
# # # #
# # # # cap.release()
# # # # cv2.destroyAllWindows()
# # #
# # #
# # # import cv2
# # # import mediapipe as mp
# # # import numpy as np
# # # import time
# # # import winsound  # Use 'os.system("beep")' on Linux
# # #
# # # # ========== INITIALIZE MEDIAPIPE ==========
# # # mp_face_mesh = mp.solutions.face_mesh
# # # face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
# # #
# # # mp_hands = mp.solutions.hands
# # # hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5)
# # #
# # # # ========== PERSON DETECTOR (SSD) ==========
# # # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")
# # # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair", "cow",
# # #            "diningtable", "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "sofa", "train", "tvmonitor"]
# # #
# # # cap = cv2.VideoCapture(0)
# # #
# # # # Dictionary to track malpractice frames per student
# # # # Format: {pid: {"malpractice_frames": 0, "last_beep": 0}}
# # # student_logs = {}
# # #
# # #
# # # def trigger_alarm():
# # #     # Frequency 1000Hz, Duration 500ms
# # #     winsound.Beep(1000, 500)
# # #
# # #
# # # while cap.isOpened():
# # #     ret, frame = cap.read()
# # #     if not ret: break
# # #
# # #     h, w = frame.shape[:2]
# # #     blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
# # #     net.setInput(blob)
# # #     detections = net.forward()
# # #
# # #     for i in range(detections.shape[2]):
# # #         conf = detections[0, 0, i, 2]
# # #         idx = int(detections[0, 0, i, 1])
# # #
# # #         if conf > 0.5 and CLASSES[idx] == "person":
# # #             # 1. PERSON LOCALIZATION
# # #             box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# # #             x1, y1, x2, y2 = box.astype(int)
# # #             person_roi = frame[max(0, y1):y2, max(0, x1):x2]
# # #
# # #             if person_roi.size == 0: continue
# # #
# # #             pid = i  # Use detection index as Unique ID for this frame
# # #             student_logs.setdefault(pid, {"malpractice_frames": 0})
# # #
# # #             # Convert ROI for MediaPipe
# # #             roi_rgb = cv2.cvtColor(person_roi, cv2.COLOR_BGR2RGB)
# # #             roi_h, roi_w = person_roi.shape[:2]
# # #
# # #             # 2. HEAD POSE DETECTION
# # #             head_suspicious = False
# # #             face_results = face_mesh.process(roi_rgb)
# # #
# # #             if face_results.multi_face_landmarks:
# # #                 for face_landmarks in face_results.multi_face_landmarks:
# # #                     # (Simplified logic based on your previous code)
# # #                     # Calculation of x, y angles would go here...
# # #                     # Let's assume 'head_suspicious' is True if Looking Left/Right/Down
# # #                     # For demo, let's use a placeholder condition:
# # #                     head_suspicious = True
# # #
# # #                     # 3. HAND POSITION DETECTION
# # #             hand_suspicious = False
# # #             hand_results = hands.process(roi_rgb)
# # #
# # #             if hand_results.multi_hand_landmarks:
# # #                 for hand_landmarks in hand_results.multi_hand_landmarks:
# # #                     # Check if hand is near the edges of the person's bounding box
# # #                     # (Hand "reaching out" to another desk)
# # #                     for lm in hand_landmarks.landmark:
# # #                         if lm.x < 0.2 or lm.x > 0.8:  # Hand is at the far left or right of their space
# # #                             hand_suspicious = True
# # #                             break
# # #
# # #             # 4. MALPRACTICE LOGIC
# # #             # If both head and hands are acting suspiciously
# # #             if head_suspicious and hand_suspicious:
# # #                 student_logs[pid]["malpractice_frames"] += 1
# # #             else:
# # #                 student_logs[pid]["malpractice_frames"] = max(0, student_logs[pid]["malpractice_frames"] - 1)
# # #
# # #             # Trigger Alarm if suspicious for more than 15 consecutive frames
# # #             status_text = "Normal"
# # #             box_color = (0, 255, 0)
# # #
# # #             if student_logs[pid]["malpractice_frames"] > 15:
# # #                 status_text = "MALPRACTICE DETECTED!"
# # #                 box_color = (0, 0, 255)
# # #                 trigger_alarm()
# # #
# # #             # 5. VISUALIZATION
# # #             cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
# # #             cv2.putText(frame, f"ID {pid}: {status_text}", (x1, y1 - 10),
# # #                         cv2.FONT_HERSHEY_SIMPLEX, 0.6, box_color, 2)
# # #
# # #     cv2.imshow("Proctoring System", frame)
# # #     if cv2.waitKey(1) & 0xFF == 27: break
# # #
# # # cap.release()
# # # cv2.destroyAllWindows()
# #
# #
# # import cv2
# # import mediapipe as mp
# # import numpy as np
# # import time
# # import winsound  # Use 'os.system("beep")' or 'print("\a")' on Linux/Mac
# #
# # # ========== INITIALIZE MEDIAPIPE ==========
# # mp_face_mesh = mp.solutions.face_mesh
# # face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
# #
# # mp_hands = mp.solutions.hands
# # hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5, max_num_hands=2)
# #
# # # ========== PERSON DETECTOR (SSD) ==========
# # # Ensure these files are in your project folder
# # net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")
# # CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair", "cow",
# #            "diningtable", "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "sofa", "train", "tvmonitor"]
# #
# # # ========== CONFIGURATION ==========
# # YAW_THRESHOLD = 18  # Degrees for Left/Right turn
# # PITCH_THRESHOLD = 12  # Degrees for Looking Down
# # HAND_EDGE_LIMIT = 0.15  # 15% from the edges of their personal box is "reaching out"
# # MALPRACTICE_LIMIT = 30  # Number of frames (~1-2 seconds) before alarm triggers
# #
# # cap = cv2.VideoCapture(0)
# # student_logs = {}  # Stores {pid: {"count": 0, "status": "Normal"}}
# #
# # print("System Initialized. Press 'ESC' to exit.")
# #
# # while cap.isOpened():
# #     ret, frame = cap.read()
# #     if not ret: break
# #
# #     h, w = frame.shape[:2]
# #     # Person Detection
# #     blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
# #     net.setInput(blob)
# #     detections = net.forward()
# #
# #     for i in range(detections.shape[2]):
# #         conf = detections[0, 0, i, 2]
# #         idx = int(detections[0, 0, i, 1])
# #
# #         if conf > 0.5 and CLASSES[idx] == "person":
# #             # 1. PERSON LOCALIZATION
# #             box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
# #             x1, y1, x2, y2 = box.astype(int)
# #             person_roi = frame[max(0, y1):y2, max(0, x1):x2]
# #
# #             if person_roi.size == 0: continue
# #
# #             pid = i  # Assign ID based on detection index
# #             student_logs.setdefault(pid, {"count": 0, "head": "Forward", "hand": "In-Center"})
# #
# #             # Prepare ROI for MediaPipe
# #             roi_rgb = cv2.cvtColor(person_roi, cv2.COLOR_BGR2RGB)
# #             roi_h, roi_w = person_roi.shape[:2]
# #
# #             # 2. HEAD POSE ESTIMATION
# #             suspicious_head = False
# #             face_results = face_mesh.process(roi_rgb)
# #
# #             if face_results.multi_face_landmarks:
# #                 for face_landmarks in face_results.multi_face_landmarks:
# #                     face_3d, face_2d = [], []
# #                     for idx_lm, lm in enumerate(face_landmarks.landmark):
# #                         if idx_lm in [33, 263, 1, 61, 291, 199]:
# #                             x, y = int(lm.x * roi_w), int(lm.y * roi_h)
# #                             face_2d.append([x, y])
# #                             face_3d.append([x, y, lm.z])
# #
# #                     face_2d = np.array(face_2d, dtype=np.float64)
# #                     face_3d = np.array(face_3d, dtype=np.float64)
# #
# #                     focal_length = 1 * roi_w
# #                     cam_matrix = np.array([[focal_length, 0, roi_h / 2], [0, focal_length, roi_w / 2], [0, 0, 1]])
# #                     dist_matrix = np.zeros((4, 1), dtype=np.float64)
# #
# #                     success, rot_vec, trans_vec = cv2.solvePnP(face_3d, face_2d, cam_matrix, dist_matrix)
# #                     rmat, _ = cv2.Rodrigues(rot_vec)
# #                     angles, _, _, _, _, _ = cv2.RQDecomp3x3(rmat)
# #
# #                     x_pitch, y_yaw = angles[0] * 360, angles[1] * 360
# #
# #                     if y_yaw < -YAW_THRESHOLD:
# #                         student_logs[pid]["head"] = "Left"; suspicious_head = True
# #                     elif y_yaw > YAW_THRESHOLD:
# #                         student_logs[pid]["head"] = "Right"; suspicious_head = True
# #                     elif x_pitch < -PITCH_THRESHOLD:
# #                         student_logs[pid]["head"] = "Down"; suspicious_head = True
# #                     else:
# #                         student_logs[pid]["head"] = "Forward"; suspicious_head = False
# #
# #             # 3. HAND DETECTION
# #             suspicious_hand = False
# #             hand_results = hands.process(roi_rgb)
# #             if hand_results.multi_hand_landmarks:
# #                 for hand_lms in hand_results.multi_hand_landmarks:
# #                     for lm in hand_lms.landmark:
# #                         # Check if hand reaches the outer 15% of the person's bounding box
# #                         if lm.x < HAND_EDGE_LIMIT or lm.x > (1 - HAND_EDGE_LIMIT):
# #                             suspicious_hand = True
# #                             student_logs[pid]["hand"] = "Out-of-Bounds"
# #                             break
# #             else:
# #                 student_logs[pid]["hand"] = "Hidden/Normal"
# #
# #             # 4. MALPRACTICE LOGIC & ALARM
# #             if suspicious_head and suspicious_hand:
# #                 student_logs[pid]["count"] += 1
# #             else:
# #                 student_logs[pid]["count"] = max(0, student_logs[pid]["count"] - 0.5)
# #
# #             # Visual Feedback
# #             box_color = (255, 0, 0)
# #             if student_logs[pid]["count"] >= MALPRACTICE_LIMIT:
# #                 box_color = (0, 0, 255)  # Red for alert
# #
# #                 cv2.putText(frame, "!!! MALPRACTICE !!!", (x1, y2 ), cv2.FONT_HERSHEY_BOLD, 0.7, (0, 0, 255), 2)
# #                 # winsound.Beep(1500, 200)  # High pitch beep
# #
# #             # 5. RENDER UI
# #             cv2.rectangle(frame, (x1, y1), (x2, y2), box_color, 2)
# #             info = f"ID:{pid} | Head:{student_logs[pid]['head']} | Hand:{student_logs[pid]['hand']}"
# #             cv2.putText(frame, info, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, box_color, 1)
# #
# #     cv2.imshow("Exam Hall AI Monitor", frame)
# #     if cv2.waitKey(1) & 0xFF == 27: break
# #
# # cap.release()
# # cv2.destroyAllWindows()
#
#
# import cv2
# import mediapipe as mp
# import numpy as np
# import math
# import winsound
#
# # ========== INITIALIZE MEDIAPIPE ==========
# mp_face_mesh = mp.solutions.face_mesh
# face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)
#
# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5, max_num_hands=2)
#
# # ========== PERSON DETECTOR (SSD) ==========
# net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")
# CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair", "cow",
#            "diningtable", "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "sofa", "train", "tvmonitor"]
#
# # ========== CONFIGURATION ==========
# YAW_THRESHOLD = 18
# PITCH_THRESHOLD = 12
# EXTEND_THRESHOLD = 0.6  # If hand is > 60% of body height away from head
# MALPRACTICE_LIMIT = 25
#
# cap = cv2.VideoCapture(0)
# student_logs = {}
#
# while cap.isOpened():
#     ret, frame = cap.read()
#     if not ret: break
#
#     h, w = frame.shape[:2]
#     blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
#     net.setInput(blob)
#     detections = net.forward()
#
#     for i in range(detections.shape[2]):
#         conf = detections[0, 0, i, 2]
#         idx = int(detections[0, 0, i, 1])
#
#         if conf > 0.5 and CLASSES[idx] == "person":
#             box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
#             x1, y1, x2, y2 = box.astype(int)
#             person_roi = frame[max(0, y1):y2, max(0, x1):x2]
#             if person_roi.size == 0: continue
#
#             pid = i
#             student_logs.setdefault(pid, {"count": 0, "dist": 0})
#             roi_rgb = cv2.cvtColor(person_roi, cv2.COLOR_BGR2RGB)
#             roi_h, roi_w = person_roi.shape[:2]
#
#             # 1. GET HEAD CENTER (Nose tip)
#             nose_coord = None
#             face_results = face_mesh.process(roi_rgb)
#             if face_results.multi_face_landmarks:
#                 # Landmark 1 is the nose tip
#                 lm = face_results.multi_face_landmarks[0].landmark[1]
#                 nose_coord = (lm.x * roi_w, lm.y * roi_h)
#
#             # 2. GET HAND POSITION & DISTANCE
#             max_dist_ratio = 0
#             hand_results = hands.process(roi_rgb)
#             if hand_results.multi_hand_landmarks and nose_coord:
#                 for hand_lms in hand_results.multi_hand_landmarks:
#                     # Landmark 12 is Middle Finger Tip (furthest point)
#                     m_tip = hand_lms.landmark[12]
#                     hand_tip_coord = (m_tip.x * roi_w, m_tip.y * roi_h)
#
#                     # Calculate Euclidean Distance
#                     pixel_dist = math.sqrt(
#                         (hand_tip_coord[0] - nose_coord[0]) ** 2 + (hand_tip_coord[1] - nose_coord[1]) ** 2)
#
#                     # Normalize distance relative to person height (roi_h)
#                     dist_ratio = pixel_dist / roi_h
#                     if dist_ratio > max_dist_ratio:
#                         max_dist_ratio = dist_ratio
#
#             # 3. LOGIC: Head + Hand Extension
#             is_extending = max_dist_ratio > EXTEND_THRESHOLD
#
#             if is_extending:
#                 student_logs[pid]["count"] += 1
#                 status_color = (0, 0, 255)
#                 msg = "HAND EXTENDED!"
#             else:
#                 student_logs[pid]["count"] = max(0, student_logs[pid]["count"] - 1)
#                 status_color = (0, 255, 0)
#                 msg = "Normal"
#
#             # 4. ALERT
#             if student_logs[pid]["count"] > MALPRACTICE_LIMIT:
#                 winsound.Beep(2000, 100)
#                 cv2.putText(frame, "ALARM: REACHING OUT", (x1, y1 - 30), cv2.FONT_HERSHEY_BOLD, 0.7, (0, 0, 255), 2)
#
#             # Visuals
#             cv2.rectangle(frame, (x1, y1), (x2, y2), status_color, 2)
#             cv2.putText(frame, f"ID:{pid} Dist:{max_dist_ratio:.2f}", (x1, y1 - 10),
#                         cv2.FONT_HERSHEY_SIMPLEX, 0.5, status_color, 1)
#
#     cv2.imshow("Distance-Based Proctoring", frame)
#     if cv2.waitKey(1) & 0xFF == 27: break
#
# cap.release()
# cv2.destroyAllWindows()


import cv2
import mediapipe as mp
import numpy as np
import math
import winsound

# ========== INITIALIZE MEDIAPIPE ==========
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(min_detection_confidence=0.5, min_tracking_confidence=0.5)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5, max_num_hands=2)


import requests




# ========== PERSON DETECTOR (SSD) ==========
# Ensure "MobileNetSSD_deploy.prototxt" and "MobileNetSSD_deploy.caffemodel" are in your folder
net = cv2.dnn.readNetFromCaffe("MobileNetSSD_deploy.prototxt", "MobileNetSSD_deploy.caffemodel")
CLASSES = ["background", "aeroplane", "bicycle", "bird", "boat", "bottle", "bus", "car", "cat", "chair", "cow",
           "diningtable", "dog", "horse", "motorbike", "person", "pottedplant", "sheep", "sofa", "train", "tvmonitor"]

# ========== CONFIGURATION & THRESHOLDS ==========
YAW_THRESHOLD = 28  # Degrees for horizontal head turn
PITCH_THRESHOLD = 12  # Degrees for vertical head tilt
DIST_THRESHOLD = 0.4  # Max allowed distance between nose and hand (ratio of body height)
MALPRACTICE_LIMIT = 20  # Frames of continuous violation before alarm (approx 1.5 seconds)
import subprocess
cap = cv2.VideoCapture(0)
student_logs = {}  # Tracks {id: {"score": 0}}

print("Monitoring Started... Press 'ESC' to stop.")

while cap.isOpened():
    ret, frame = cap.read()
    if not ret: break
    frame_copy = frame.copy()
    h, w = frame.shape[:2]
    blob = cv2.dnn.blobFromImage(frame, 0.007843, (300, 300), 127.5)
    net.setInput(blob)
    detections = net.forward()

    for i in range(detections.shape[2]):
        conf = detections[0, 0, i, 2]
        idx = int(detections[0, 0, i, 1])

        if conf > 0.5 and CLASSES[idx] == "person":
            # 1. LOCALIZATION
            box = detections[0, 0, i, 3:7] * np.array([w, h, w, h])
            x1, y1, x2, y2 = box.astype(int)
            person_roi = frame[max(0, y1):y2, max(0, x1):x2]
            if person_roi.size == 0: continue

            roi_h, roi_w = person_roi.shape[:2]
            pid = i
            student_logs.setdefault(pid, {"score": 0, "head": "Forward", "dist": 0})

            # Convert to RGB for MediaPipe
            roi_rgb = cv2.cvtColor(person_roi, cv2.COLOR_BGR2RGB)

            # 2. HEAD POSE & NOSE COORDINATES
            nose_2d = None
            suspicious_head = False
            face_results = face_mesh.process(roi_rgb)

            if face_results.multi_face_landmarks:
                for face_landmarks in face_results.multi_face_landmarks:
                    face_2d, face_3d = [], []
                    for idx_lm, lm in enumerate(face_landmarks.landmark):
                        if idx_lm == 1:  # Nose tip
                            nose_2d = (lm.x * roi_w, lm.y * roi_h)

                        if idx_lm in [33, 263, 1, 61, 291, 199]:
                            x, y = int(lm.x * roi_w), int(lm.y * roi_h)
                            face_2d.append([x, y])
                            face_3d.append([x, y, lm.z])

                    # SolvePnP for Angles
                    face_2d = np.array(face_2d, dtype=np.float64)
                    face_3d = np.array(face_3d, dtype=np.float64)
                    focal_length = 1 * roi_w
                    cam_matrix = np.array([[focal_length, 0, roi_h / 2], [0, focal_length, roi_w / 2], [0, 0, 1]])
                    success, rot_vec, trans_vec = cv2.solvePnP(face_3d, face_2d, cam_matrix, np.zeros((4, 1)))
                    rmat, _ = cv2.Rodrigues(rot_vec)
                    angles, _, _, _, _, _ = cv2.RQDecomp3x3(rmat)

                    p, y = angles[0] * 360, angles[1] * 360
                    if y < -YAW_THRESHOLD:
                        student_logs[pid]["head"] = "Left"; suspicious_head = True
                    elif y > YAW_THRESHOLD:
                        student_logs[pid]["head"] = "Right"; suspicious_head = True
                    elif p < -PITCH_THRESHOLD:
                        student_logs[pid]["head"] = "Down";
                        # suspicious_head = True
                    else:
                        student_logs[pid]["head"] = "Forward"

            # 3. HAND DISTANCE & POSITION
            suspicious_hand = False
            max_hand_dist = 0
            hand_results = hands.process(roi_rgb)

            if hand_results.multi_hand_landmarks and nose_2d:
                for hand_lms in hand_results.multi_hand_landmarks:
                    # Index 12 is Middle Finger Tip (point of maximum reach)
                    tip = hand_lms.landmark[12]
                    tip_coords = (tip.x * roi_w, tip.y * roi_h)

                    # Euclidean Distance
                    dist = math.sqrt((tip_coords[0] - nose_2d[0]) ** 2 + (tip_coords[1] - nose_2d[1]) ** 2)
                    norm_dist = dist / roi_h  # Normalize by person height
                    if norm_dist > max_hand_dist: max_hand_dist = norm_dist

                student_logs[pid]["dist"] = max_hand_dist
                if max_hand_dist > DIST_THRESHOLD:
                    suspicious_hand = True

            # 4. MALPRACTICE ENGINE (Combined Logic)
            # Flag if Head is turned OR Hand is reaching too far
            if suspicious_head or suspicious_hand:
                student_logs[pid]["score"] += 1
            else:
                student_logs[pid]["score"] = max(0, student_logs[pid]["score"] - 0.5)

            # 5. ALARM & UI
            color = (0, 255, 0)
            if student_logs[pid]["score"] > MALPRACTICE_LIMIT or suspicious_hand:
                color = (0, 0, 255)
                cv2.imwrite("sample.png",person_roi)
                subprocess.run([
                    r"C:\Users\shrey\AppData\Local\Programs\Python\Python36\python.exe",
                    r"C:\Users\shrey\OneDrive\Attachments\Desktop\main_proj\exam_proctoring\myapp\rec_face.py",

                ]
                )
                file_path = "sample.txt"
                with open(file_path, 'r', encoding='utf-8') as file:
                    content = file.read()

                if len(content)>0:
                    winsound.Beep(1000, 100)  # Beep alert
                    cv2.putText(frame, "MALPRACTICE DETECTED", (x1, y2 ),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)

                    url = "http://127.0.0.1:8000/myapp/insert_noti/"
                    cv2.imwrite("image.jpg",frame_copy)
                    # Data (ID)
                    data = {
                        "hid": "1",
                        "sid": content
                    }

                    # Image file
                    files = {
                        "image": open("image.jpg", "rb")
                    }

                    response = requests.post(url, data=data, files=files)

                    print(response.status_code)
                    print(response.text)

            # Display individual stats
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
            label = f"ID:{pid} | {student_logs[pid]['head']} | Reach:{student_logs[pid]['dist']:.2f}"
            cv2.putText(frame, label, (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)

    cv2.imshow("AI Proctoring System", frame)
    if cv2.waitKey(1) & 0xFF == 27: break

cap.release()
cv2.destroyAllWindows()