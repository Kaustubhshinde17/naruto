# Naruto Hand Gesture Recognition

This project uses MediaPipe and OpenCV to detect hand gestures and overlay Naruto Jutsu effects.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Run the System**:
    ```bash
    python main.py
    ```

## Features

*   **Hand Tracking**: Detects hands in real-time using MediaPipe.
*   **Jutsu Recognition & Effects**:
    *   **Tiger Seal** (Index + Middle fingers up): **Massive Fireball (Katon)**.
    *   **Open Palm**: **Giant Rasengan**.
    *   **Fist**: **Chidori (Lightning Blade)**.
    *   **Peace Sign**: **Multi Shadow Clone Jutsu** (100 clones screen tile effect).
*   **UI Dashboard**: on-screen "Ninja Scroll" with visual hand icons to guide you.

## How to Run

1.  Open Terminal/Command Prompt.
2.  Navigate to the project folder:
    ```bash
    cd py_naruto_hands
    ```
3.  Run the main script:
    ```bash
    python main.py
    ```

