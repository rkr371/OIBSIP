# OIBSIP Python Projects

This repository contains three Python projects developed as part of the OIBSIP project work:

1. **Nova – Python Voice Assistant** (`nova.py`)
2. **Advanced BMI Calculator** (`BMI-calculate.py`)
3. **Random Password Generator** (`ran-pass.py`)

The applications are designed primarily for **Google Colab**, using notebook-friendly interfaces where applicable.

---

## Table of Contents

- [Project Overview](#project-overview)
- [1. Nova – Python Voice Assistant](#1-nova--python-voice-assistant)
- [2. Advanced BMI Calculator](#2-advanced-bmi-calculator)
- [3. Random Password Generator](#3-random-password-generator)
- [Requirements](#requirements)
- [How to Run in Google Colab](#how-to-run-in-google-colab)
- [Project File Structure](#project-file-structure)
- [Limitations and Notes](#limitations-and-notes)

---

## Project Overview

| Project | Purpose | Main Technologies |
|---|---|---|
| Nova Voice Assistant | Recognizes spoken commands and responds with voice or actions | Python, SpeechRecognition, browser JavaScript, Google Colab |
| BMI Calculator | Calculates BMI, categorizes results, saves records, and displays history and graphs | Python, SQLite, pandas, Matplotlib, ipywidgets |
| Random Password Generator | Creates secure passwords with configurable character rules and a notebook GUI | Python, `secrets`, `string`, ipywidgets |

---

## 1. Nova – Python Voice Assistant

**File:** `nova.py`

Nova is a browser-assisted voice assistant that accepts microphone recordings in Google Colab, converts the audio for speech recognition, identifies the user's command, and responds with text and browser-based speech synthesis.

### Features

- **Voice input:** Uses the browser microphone to record speech.
- **Speech recognition:** Uses the Google Speech Recognition service with the `en-IN` language setting.
- **Text-to-speech:** Speaks responses using browser speech synthesis.
- **Date and time:** Announces the current date or time.
- **Google search:** Creates and opens a Google search in a new browser tab.
- **Weather lookup:** Uses Open-Meteo geocoding and forecast APIs to retrieve current temperature, apparent temperature, and humidity for a requested city.
- **Reminders:** Schedules a reminder after a specified number of seconds, minutes, or hours.
- **Local knowledge base:** Answers a small set of built-in questions about Python, AI, machine learning, voice assistants, HTML, and computers.
- **Custom commands:** Lets the user add a command and response, then saves custom commands to `custom_commands.json`.
- **Intent recognition:** Routes recognized phrases to the relevant assistant function.
- **Exit commands:** Supports `exit`, `quit`, `stop`, and `goodbye`.

### Example commands

- “Hello”
- “What time is it?”
- “What is today's date?”
- “Search for Python tutorials”
- “Weather in Surat”
- “Remind me in 10 minutes to study”
- “Who are you?”
- “Add custom command”
- “Goodbye”

### How it works

1. The assistant starts and greets the user.
2. The browser displays a microphone recording control.
3. The recorded audio is transferred to Python and converted to WAV using FFmpeg.
4. SpeechRecognition sends the recording to Google's recognition service.
5. Nova identifies the command's intent and calls the corresponding function.
6. The result is printed and, when possible, spoken through the browser.

### Dependencies and services

- `speech_recognition`
- Google Colab `output`
- IPython display tools
- FFmpeg
- Browser microphone and speech-synthesis APIs
- Internet access for Google speech recognition, Google search, and Open-Meteo

---

## 2. Advanced BMI Calculator

**File:** `BMI-calculate.py`

The BMI Calculator is a notebook-based graphical application. It accepts a user's name, weight in kilograms, and height in metres, calculates BMI, displays a category, and stores the result in an SQLite database.

### Features

- User name input
- Weight input in kilograms
- Height input in metres
- BMI calculation using:

  `BMI = weight (kg) / height (m)²`

- BMI category classification:
  - Underweight: BMI below 18.5
  - Normal: BMI from 18.5 to below 25
  - Overweight: BMI from 25 to below 30
  - Obese: BMI 30 or above
- Input validation for empty names and non-positive measurements
- Colour-coded BMI result display
- Automatic record saving to SQLite
- User-specific BMI history
- BMI history graph using Matplotlib
- Date and time recorded for each saved result

### Database

The application creates a database named `bmi_database.db` with a `bmi_records` table.

Each record stores:

- Record ID
- Username
- Weight
- Height
- BMI value
- BMI category
- Date and time

### How it works

1. Enter a name, weight, and height.
2. Click **Calculate BMI**.
3. The application validates the values and calculates BMI.
4. It displays the BMI value and category.
5. The result is saved to the database.
6. Use **View History** to display saved records for the entered username.
7. Use **Show BMI Graph** to plot the user's saved BMI values.

### Dependencies

- `sqlite3` (Python standard library)
- `pandas`
- `matplotlib`
- `ipywidgets`
- IPython display tools

**Health note:** BMI is a screening measure, not a diagnosis. The program's categories are adult categories and are not appropriate for assessing teenagers or children.

---

## 3. Random Password Generator

**File:** `ran-pass.py`

The Random Password Generator provides an interactive notebook interface to generate passwords using Python's cryptographically secure `secrets` module.

### Features

- Password length slider (8–64 characters)
- Uppercase letters option
- Lowercase letters option
- Numbers option
- Symbols option
- Validation requiring at least two character types
- Validation enforcing a minimum length of 8
- Guarantees at least one character from each selected character type
- Secure random selection and shuffling using `secrets`
- Option to exclude ambiguous characters such as `0`, `O`, `o`, `l`, `1`, and `I`
- Password strength label: Weak, Medium, or Strong
- Automatic clipboard-copy attempt after generation
- Manual **Copy to Clipboard** button
- Session-only history of the last five generated passwords

### How it works

1. Choose a password length.
2. Select at least two character categories.
3. Optionally enable ambiguous-character exclusion.
4. Click **Generate Password**.
5. The generator selects at least one character from each selected category.
6. It fills the remaining positions from the combined selected character pool.
7. It securely shuffles the characters and displays the password.
8. The strength label and recent-password history are updated.
9. The application attempts to copy the generated password to the clipboard.

### Dependencies

- `secrets` (Python standard library)
- `string` (Python standard library)
- `ipywidgets`
- IPython display tools
- `pyperclip` for the automatic clipboard-copy attempt

### Security note

The password history is kept in Python session memory and is not written to a file. It still displays generated passwords in the notebook, so avoid using the application on a shared or publicly visible screen. The strength label is a simple project heuristic and not a formal password-strength audit.

---

## Requirements

Use Python 3 in Google Colab or another compatible Jupyter environment.

Install the required third-party packages in a notebook cell as needed:

```python
!pip install SpeechRecognition pandas matplotlib ipywidgets pyperclip
```

Nova also needs FFmpeg. In Google Colab, install it if it is not already available:

```python
!apt-get update -qq
!apt-get install -y ffmpeg
```

The BMI Calculator uses SQLite, which is included with Python. The password generator uses `secrets` and `string`, which are also included with Python.

---

## How to Run in Google Colab

For each project:

1. Open [Google Colab](https://colab.research.google.com/).
2. Create a new notebook.
3. Upload the corresponding `.py` file or copy its contents into a code cell.
4. Install any required dependencies.
5. Run the code cell.
6. Follow the displayed interface or prompts.

### Project-specific notes

- **Nova:** Allow microphone access in the browser. Internet access is required for online speech recognition and weather requests. The browser must support speech synthesis for spoken responses.
- **BMI Calculator:** Records are stored in `bmi_database.db` in the current runtime. Download or back up the database if you need to keep it after a temporary Colab session ends.
- **Password Generator:** Clipboard access depends on browser permissions and the notebook environment. If clipboard integration is unavailable, the password remains visible for manual copying.

---

## Project File Structure

```text
OIBSIP/
├── README.md
├── nova.py
├── BMI-calculate.py
├── ran-pass.py
├── custom_commands.json   # Created by Nova when custom commands are saved
└── bmi_database.db        # Created by the BMI Calculator
```

The JSON and SQLite files are runtime-generated data files; they may not exist until the relevant application has been used.

---

## Limitations and Notes

- These projects are built for Google Colab/Jupyter-style execution and are not all conventional standalone desktop applications.
- Nova relies on browser microphone capture, online speech recognition, browser speech synthesis, and external APIs.
- Nova's knowledge base is limited to predefined topics; unknown questions are not answered by a general AI model.
- The BMI Calculator uses basic adult BMI ranges and should not be used as a medical diagnostic tool.
- The password generator's strength indicator is a simple length-and-diversity score.
- Password history is temporary, but passwords are visibly rendered in the notebook during the session.
- Clipboard functionality may vary by browser and runtime.

---

## Author / Project

**OIBSIP – Python Project Collection**

This README describes the functionality implemented in the supplied Python files.
