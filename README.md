# 💬 Tkinter Language Translator

A simple, modern, and functional desktop language translation app built with Python and Tkinter. This application uses the `deep-translator` library to provide fast and accurate translations between dozens of languages.

This project was developed as part of coursework for Sathyabama University (School of Computing).

## ✨ Features

* **Modern UI:** Uses `tkinter.ttk` themed widgets and a responsive `.grid()` layout.
* **Auto-Detect:** Automatically detects the source language.
* **Swap Languages (↔):** Instantly swap the source and destination languages and text.
* **Copy to Clipboard:** Easily copy the translated text with a single click.
* **Clear All (X):** A quick button to clear both text fields.
* **Error Handling:** A status bar displays helpful messages and errors (like "Please check internet connection") without crashing the app.
* **Scrollbars:** Both input and output text boxes have scrollbars that appear when needed.

## 🛠️ Technologies Used

* **Python 3**
* **Tkinter** (specifically `tkinter.ttk` for modern widgets)
* **deep-translator:** A flexible library to access Google's translation API.

---

## 🚀 Getting Started

Follow these instructions to get the application running on your local machine.

### 1. Prerequisites

* You must have **Python 3** installed on your computer.

### 2. Installation

1.  **Clone the repository (optional):**
    ```bash
    git clone [https://github.com/RamyaS1184/Gen-AI.git](https://github.com/RamyaS1184/Gen-AI.git)
    cd Gen-AI
    ```
    *(Or, you can just download the `app.py` file directly.)*

2.  **Install the required library:**
    This project depends on the `deep-translator` library. You can install it using pip:
    ```bash
    pip install deep-translator
    ```

### 3. How to Run

Once the library is installed, you can run the application from your terminal:

```bash
# If your file is named app.py
python app.py
