# Smart Body Posture Recognition & Guidance System

### GLA University · Department of Computer Science Engineering & Applications
**B.Tech CSE Mini Project · Team OG-Coders (T-89)**

## Overview

The **Smart Body Posture Recognition & Guidance System** is a computer-vision-based application designed to guide users into maintaining correct posture during health kiosk measurements.

The system uses a camera to detect body landmarks with **MediaPipe Pose** and evaluates posture using a rule-based validation engine. It provides real-time visual feedback and voice guidance to help users correct their posture before a simulated measurement process begins.

The project supports three measurement modes:
- Blood Pressure (BP)
- Weight and BMI
- ECG

## Key Features

### 1. Real-Time Posture Detection
- Detects human body landmarks using MediaPipe Pose.
- Processes camera input using OpenCV.
- Evaluates body alignment and posture in real time.

### 2. Posture Evaluation
- Rule-based posture validation.
- Checks posture requirements for BP, Weight and ECG modes.
- Identifies common errors such as slouching, crossed legs and incorrect arm positioning.

### 3. Voice and Audio Guidance
- Browser-based voice guidance using the Web Speech API.
- Python text-to-speech support using `pyttsx3` in the desktop application.
- Audio prompts help users understand and correct detected posture errors.
- Feedback controller helps manage the timing of guidance messages.

### 4. Visual Feedback
- Displays detected posture and correction instructions.
- Uses visual indicators to help users understand posture errors.
- Provides feedback during the posture-checking process.

### 5. Hold Timer and Sensor Simulation
- Checks whether the user maintains the required posture.
- Includes a simulated kiosk measurement workflow.
- Demonstrates BP, Weight and ECG measurement interfaces.

### 6. Testing and Documentation
- Includes automated tests for core project components.
- Includes project architecture and academic documentation.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python, JavaScript |
| Computer Vision | OpenCV |
| Pose Detection | MediaPipe |
| Backend | Flask |
| Frontend | HTML, CSS, JavaScript |
| Browser Voice | Web Speech API |
| Desktop Voice | pyttsx3 |
| Data Processing | NumPy |
| Testing | Pytest |

## Project Structure

```text
Smart-Body-Posture-Recognition-Guidance-System/
│
├── config/
│   └── posture_rules.json
│
├── data/
│
├── docs/
│   ├── ARCHITECTURE.md
│   └── PROJECT_REPORT.md
│
├── models/
│
├── src/
│   ├── api/
│   │   ├── app.py
│   │   └── routes_posture.py
│   │
│   ├── controller/
│   │   └── feedback_controller.py
│   │
│   ├── pose/
│   │
│   ├── rules/
│   │
│   └── tts/
│       ├── __init__.py
│       └── tts_engine.py
│
├── static/
│   ├── css/
│   ├── js/
│   │   ├── audio_guidance.js
│   │   └── kiosk.js
│   └── index.html
│
├── tests/
│
├── app.py
├── run_kiosk.py
├── run_desktop_app.py
├── requirements.txt
└── README.md
```

## Installation and Setup

### Prerequisites
- Python 3.10 or later
- Git
- Webcam (for real-time camera-based posture detection)

### 1. Clone the Repository

```bash
git clone https://github.com/prashantsingh10psb/Smart-Body-Posture-Recognition-Guidance-System---Mini_project.git

cd Smart-Body-Posture-Recognition-Guidance-System---Mini_project
```

### 2. Create a Virtual Environment

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Run the Kiosk Application

```bash
python run_kiosk.py
```

Open the local address displayed in the terminal, commonly:

```text
http://127.0.0.1:5000
```

Allow camera access in your browser when prompted.

### 5. Run the Desktop Application

```bash
python run_desktop_app.py
```

The desktop application uses the Python-based TTS implementation. Voice output also depends on the operating system's available speech support.

## Voice Guidance

The project includes two voice-guidance implementations:

**Web Kiosk**
- Uses the browser's Web Speech API.
- Speech is generated through `window.speechSynthesis` and `SpeechSynthesisUtterance`.
- Implemented in `static/js/audio_guidance.js`.

**Desktop Application**
- Uses Python's `pyttsx3` text-to-speech library.
- Implemented in `src/tts/tts_engine.py`.

The feedback controller in `src/controller/feedback_controller.py` helps manage posture-related feedback before it is delivered to the user.

## Running Tests

Activate your virtual environment and run:

```bash
python -m pytest tests -v
```

## Main Project Modules

| Module | Responsibility |
|---|---|
| `src/pose/` | Pose detection and body landmark processing |
| `src/rules/` | Posture validation rules |
| `src/controller/` | Feedback and posture-state control |
| `src/tts/` | Python text-to-speech |
| `src/api/` | Flask backend and API routes |
| `static/js/` | Frontend interaction and browser voice guidance |
| `config/` | Posture rule configuration |
| `tests/` | Automated tests |

## Project Documentation

Refer to the `docs/` directory for the detailed system architecture and academic project report.

## Team

**Team Name:** OG-Coders  
**Team ID:** T-89  
**Project Mentor:** Rohit Kumar Gupta Sir  
**Institution:** GLA University

## Future Improvements

- Improve posture detection accuracy under different lighting conditions.
- Expand posture rules and calibration options.
- Improve voice-guidance customization.
- Integrate with real measurement hardware instead of simulated sensors.
- Extend analytics and session reporting.

## Disclaimer

This project is an academic prototype for posture guidance and kiosk workflow simulation. It is not a certified medical device and should not be used as a replacement for professional medical assessment.
