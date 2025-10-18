# 🛡️ Keylog Demo - Defensive Cybersecurity Project

A **defensive cybersecurity project** built to understand how keylogging works — safely and ethically.  
This project simulates keylogging activity using **synthetic data** and provides a **Flask-based dashboard** for log visualization and pattern analysis.

---

## 🎯 Objective
To learn how keyloggers function in order to:
- Understand potential threats.
- Study detection mechanisms.
- Improve awareness about system-level monitoring and data protection.

---

## 🧩 Features
- 🧠 **Synthetic Keystroke Generator:** Simulates keylogging behavior (no real user data).
- 📊 **Flask Dashboard:** Visualizes total keystrokes, unique windows, and key frequency.
- 🧰 **Python Based:** Lightweight, cross-platform, and educationally safe.

---

## ⚙️ Tech Stack
- **Language:** Python (v3.13+)
- **Framework:** Flask
- **Libraries:** Pynput, Dateutil, JSON, etc.
- **Environment:** VS Code + Virtualenv

---

## 🚀 How to Run
```bash
# Clone the repo
git clone https://github.com/Amit-kumar-chaudhary-1527/keylog-demo-defensive.git
cd keylog-demo-defensive

# Setup virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Generate synthetic data
python simulator\generate_logs.py

# Start Flask server
python server\app.py

