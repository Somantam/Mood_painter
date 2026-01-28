# AI-4-Creativity-Project-Template (25/26)



## Student name: Soman Tamang
## Student number: 2320332
## Project title: AI Music Mood Painter (Multimedia Emotion System)
## Link to project video recording: https://drive.google.com/file/d/1H42OGZxyug_O0nFoGECokJHDiYN_S3F1/view
## 🎨 Project Overview
The **AI Music Mood Painter** is a desktop application that translates human emotions into a synchronized audiovisual experience.

Unlike standard sentiment analysis tools that just output a score (e.g., "Positive: 0.8"), this project focuses on **Generative Creativity**. It uses high-dimensional **Word Embeddings (GloVe)** to map complex emotional states (e.g., "bittersweet," "anxious jitter") into specific aesthetic parameters—generating an abstract painting and a musical composition that "feel" like the user's input.

This project addresses specific learning outcomes:
* **LO1 (Advanced AI):** Replaces simple dictionary lookups with a Vector Regression model using `Gensim` and `Scikit-Learn`.
* **LO3 (Real-Time Media):** Implements a custom NumPy-based sound synthesizer to achieve millisecond-level synchronization between audio and visual pulses.

---

## ⚙️ Setup Instructions

### 1. Prerequisites
Ensure you have **Anaconda** or **Miniconda** installed. This project requires **Python 3.10** to manage dependencies effectively.

### 2. Environment Setup
Open your terminal and run the following commands to create the environment and install the required libraries.

```bash
# 1. Create the environment
conda create -n moodpainter python=3.10
conda activate moodpainter

# 2. Install Dependencies
pip install numpy scikit-learn pygame midiutil gensim

Note: We do NOT need pyaudio or portaudio as this project uses a custom NumPy synthesizer for better cross-platform compatibility.
```
## 3. Running the Application
Once the installation is complete:
```
python main.py
```
First Run: The application will download the glove-twitter-25 model (approx. 100MB). This happens only once.

Usage:

The GUI window will open.

Type a phrase describing your mood (e.g., "I feel like a storm is coming").

Press ENTER.

Watch the visuals pulse and hear the generative melody in real-time.

## File Structure & Implementation Details
```
mood_painter/
├── main.py                 # Entry Point: Runs the Pygame Loop & Event Handling
├── requirements.txt        # List of dependencies
├── README.md               # Project Documentation
├── mood_music.mid          # (Auto-generated) The MIDI file of the last session
└── core/                   # Backend Logic Package
    ├── __init__.py         # Package initializer
    ├── emotion_ai.py       # LO1: Handles Word Embeddings & Regression Mapping
    ├── music_gen.py        # Procedural generation of melody structure
    ├── sound_synth.py      # Custom NumPy Synthesizer (replaces PyAudio)
    └── visual_engine.py    # LO3: Handles Dynamic Visuals & Pulse Sync

```
## Module Breakdown
main.py: The "Conductor." It initializes the Pygame window, captures user keyboard input, and coordinates the flow between the AI analysis and the audiovisual playback loop.

core/emotion_ai.py: The "Brain."

Loads the pre-trained GloVe model.

Converts user sentences into 25-dimensional vectors.

Uses Linear Regression to predict 5 parameters: Red, Green, Blue, Tempo, and Pitch Shift.

core/music_gen.py: The "Composer."

Takes the Tempo and Pitch from the AI.

Selects a scale (Major for positive, Minor for negative).

Generates a sequence of notes and timestamps.

core/sound_synth.py: The "Instrument."

A custom audio engine written in Python.

Uses numpy to generate sine waves mathematically in real-time.

Solves the "silence" issue often found with standard MIDI players on Mac.

core/visual_engine.py: The "Artist."

Draws abstract circles using the predicted color palette.

Contains the update(current_beat) function which expands/contracts the shapes exactly when a musical note is triggered.  

## Technologies Used
Language: Python 3.10

GUI & Game Loop: Pygame

AI & Embeddings: Gensim (GloVe Model), Scikit-Learn

Audio Synthesis: NumPy, Pygame Mixer

Math & Vector Logic: NumPy
