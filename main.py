import cv2
import mediapipe as mp
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import time

# --- Spotify Authentication ---
sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id="b995e75ea5e44694bd9c556758a892ba",
    client_secret="2a476e73915d43b88130d53eafc75aca",
    redirect_uri="https://spotify-token-auth.glitch.me/callback",
    scope="user-modify-playback-state,user-read-playback-state,user-read-currently-playing"
))

# --- MediaPipe Setup ---
mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# --- Gesture Recognition Function ---
def get_gesture(landmarks):
    try:
        tips = [4, 8, 12, 16, 20]
        fingers = []

        # Thumb
        if landmarks[tips[0]].x < landmarks[tips[0] - 1].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers
        for i in range(1, 5):
            if landmarks[tips[i]].y < landmarks[tips[i] - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        # Gesture logic
        if fingers == [0, 1, 1, 1, 1]:
            return "Open Palm"
        elif fingers == [1, 0, 0, 0, 0]:
            return "Thumbs Up"
        elif fingers == [0, 0, 0, 0, 0]:
            return "Fist"
        elif fingers == [0, 0, 0, 0, 1]:
            return "Thumbs Down"
        else:
            return "Unknown"
    except Exception:
        return "Unknown"


# --- Safer Volume Control Function ---
def set_volume(sp, change):
    try:
        playback = sp.current_playback()
        if playback and playback['device']:
            current_volume = playback['device']['volume_percent']
            new_volume = min(100, max(0, current_volume + change))
            device_id = playback['device']['id']
            sp.volume(new_volume, device_id)
            print(f"🔊 Volume changed from {current_volume}% to {new_volume}%")
        else:
            print("⚠️ No active playback device found.")
    except Exception as e:
        print(f"⚠️ Volume Error: {e}")


# --- Spotify Control Function ---
def perform_action(gesture, sp):
    """Map recognized gestures to Spotify controls"""
    try:
        if gesture == "Open Palm":
            sp.next_track()
            print("▶️ Next Track")

        elif gesture == "Thumbs Up":
            set_volume(sp, +10)

        elif gesture == "Thumbs Down":
            set_volume(sp, -10)

        elif gesture == "Fist":
            sp.pause_playback()
            print("⏸️ Playback Paused")

        else:
            pass  # Ignore unknowns
    except Exception as e:
        print(f"⚠️ Error in perform_action(): {e}")


# --- Main Loop ---
cap = cv2.VideoCapture(0)
last_action_time = 0
cooldown = 3  # seconds

print("🎵 Gesture-based Spotify Control Started (Press Q to quit)")

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        print("⚠️ Camera frame not captured. Retrying...")
        continue

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    try:
        results = hands.process(rgb)

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                gesture = get_gesture(hand_landmarks.landmark)
                cv2.putText(frame, gesture, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)

                if time.time() - last_action_time > cooldown and gesture != "Unknown":
                    try:
                        perform_action(gesture, sp)
                    except Exception as e:
                        print(f"❌ Spotify Action Error: {e}")
                    last_action_time = time.time()

    except Exception as e:
        print(f"⚠️ Hand detection error: {e}")

    cv2.putText(frame, "Press Q to Quit", (10, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (200, 200, 200), 2)
    cv2.imshow('Gesture Spotify Control', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()


