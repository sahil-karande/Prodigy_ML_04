# 🎵 Hand Gesture Recognition with Spotify Control

This project combines **Computer Vision** and **Spotify Web API integration** to create a smart system that allows you to **control music playback using hand gestures** in real time — no keyboard or mouse required! 🖐️🎶  

---

## 📌 Overview

The system uses your webcam to detect hand gestures (like palm, fist, thumbs-up, etc.) using **MediaPipe** and **OpenCV**, then maps these gestures to specific **Spotify actions** via the **Spotify Web API** using the `Spotipy` library.

You can play, pause, skip, or adjust volume — all with simple hand movements.

---

## 🎯 Features

- 🖐️ Real-time hand tracking using **MediaPipe**
- 🎵 Spotify control (Play / Pause / Next / Previous)
- 🔊 Volume adjustment using gestures
- ⚡ Works in real time with your webcam
- 🧠 Gesture classification using hand landmarks
- 🔐 Secure OAuth-based Spotify login

---

## 🧩 How It Works

1. The webcam captures your hand movements.
2. **MediaPipe** processes the frame to detect 21 key hand landmarks.
3. Based on landmark positions, the system classifies gestures like:
   - ✊ **Fist** → Pause  
   - ✋ **Palm** → Play / Next Track 
   - 👍 **Raise Hand** → Volume Up  
   - 👎 **Lower Hand** → Volume Down  
4. The recognized gesture triggers a corresponding **Spotify Web API** command via `Spotipy`.

---

## ⚙️ Tech Stack

| Component | Technology |
|------------|-------------|
| Programming Language | Python |
| Computer Vision | OpenCV |
| Hand Tracking | MediaPipe |
| Music API | Spotify Web API |
| Authentication | OAuth 2.0 |
| Spotify Integration | Spotipy |

---

## 🚀 Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/yourusername/hand-gesture-spotify-control.git
cd hand-gesture-spotify-control
2️⃣ Install Dependencies
bash
Copy code
pip install opencv-python mediapipe spotipy numpy
3️⃣ Spotify Developer Setup
Go to Spotify Developer Dashboard

Create a new app

Add redirect URI → https://spotify-token-auth.glitch.me/callback

Copy your Client ID and Client Secret

🧠 Usage
Step 1: Authenticate with Spotify
Run the authentication script:

bash
Copy code
python spotify_test.py
Follow the redirect URL and paste it when prompted.

Step 2: Run Gesture Control
bash
Copy code
python main.py
Now show your hand gestures in front of the webcam to control Spotify!

🛠️ Troubleshooting
If hand detection fails → ensure good lighting and proper camera angle.

If Spotify commands don’t work → make sure you have a Premium Spotify account.

If protobuf error appears → reinstall with a compatible version:

bash
Copy code
pip install protobuf==4.25.3
🎓 Learning Outcomes
Real-time Computer Vision pipeline design

Gesture recognition using landmark detection

API integration via Spotify Web API

Implementing OAuth authentication

Building human-computer interaction systems

🧩 Future Enhancements
Add more complex gestures (e.g., circular motion for volume control)

Integrate with YouTube or VLC

Add voice + gesture hybrid control

Deploy as a desktop app using Electron or PyQt

📸 Demo Preview
🎥 Coming Soon: A short demo showing real-time Spotify gesture control in action!

🏷️ Tags
#Python #ComputerVision #MediaPipe #OpenCV #SpotifyAPI #Spotipy
#AI #MachineLearning #GestureRecognition #ProdigyInfotech

👨‍💻 Developed by
Sahil Karande
🎓 AI Engineering Student | 💼 Prodigy Infotech Intern | 🤖 Passionate about AI + Automation