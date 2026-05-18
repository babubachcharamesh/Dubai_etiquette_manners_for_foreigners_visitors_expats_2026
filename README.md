# 🕌 Dubai Culture Compass

<div align="center">

![Dubai Culture Compass](https://img.shields.io/badge/Dubai-Culture%20Compass-D4AF37?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.45+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**Your Comprehensive Interactive Guide to Navigating Emirati Society with Grace & Respect**

*مرحباً بكم في دبي — Welcome to Dubai*

[🚀 Live App](https://your-app-name.streamlit.app) • [📖 Documentation](#documentation) • [🤝 Contributing](#contributing)

</div>

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [App Pages](#app-pages)
- [Tech Stack](#tech-stack)
- [Project Structure](#project-structure)
- [Local Setup](#local-setup)
- [Deploy to Streamlit Cloud](#deploy-to-streamlit-cloud)
- [Cultural Topics Covered](#cultural-topics-covered)
- [Contributing](#contributing)
- [License](#license)
- [Disclaimer](#disclaimer)

---

## 🌟 Overview

**Dubai Culture Compass** is a rich, interactive Streamlit web application designed to help tourists, business travelers, expatriates, and anyone visiting or living in Dubai to understand and respect the local Emirati culture, laws, and social customs.

The application covers **9 major etiquette categories**, **50+ detailed cultural topics**, an interactive **10-question quiz**, **5 real-life scenario challenges**, a **quick reference guide** with fines and emergency numbers, and a full-text **search** across all content.

The UI features a premium dark-mode design inspired by Dubai's gold-and-midnight aesthetic, complete with Arabic typography, micro-animations, and glassmorphism-style cards.

---

## ✨ Features

| Feature | Description |
|---|---|
| 📚 **Etiquette Guide** | 9 categories with 25+ detailed sections on every aspect of Dubai culture |
| 🧠 **Knowledge Quiz** | 10 carefully crafted questions with instant feedback and scoring |
| 🎭 **Real-Life Scenarios** | 5 interactive scenario challenges that simulate real situations in Dubai |
| 📊 **Quick Reference** | Critical rules, fines & penalties, emergency numbers, and 2026 holiday calendar |
| 🔍 **Smart Search** | Full-text search across all etiquette content and quiz questions |
| 📈 **Progress Tracker** | Session-persistent score tracker shown in the sidebar |
| 🎨 **Premium Dark UI** | Dubai-inspired gold & midnight blue theme with Google Fonts and animations |
| 🌐 **Arabic Typography** | Noto Sans Arabic font for authentic Arabic text rendering |

---

## 📱 App Pages

### 🏠 Home
The landing page features a hero banner with the app title in Arabic and English, a stats row showing content metrics, a 6-card grid of featured topics, and a comprehensive Do's & Don'ts quick-reference panel.

### 📚 Etiquette Guide
Browse all 9 etiquette categories via a dropdown selector. Each category displays richly formatted cards with do/don't examples, pro tips, and warnings. Categories include:

- 🤝 Social Etiquette
- 👔 Dress Code
- 🌙 Ramadan Etiquette
- 🚶 Public Behavior
- 💼 Business Etiquette
- 🏛️ Political Sensitivities
- 🎭 Traditional & Cultural
- 🍽️ Dining Etiquette
- 🚗 Transportation

### 🧠 Knowledge Quiz
A sequential 10-question quiz covering real-world scenarios. Each question provides:
- Multiple-choice options (A–D)
- Instant correct/incorrect feedback
- Detailed cultural explanation
- Session score tracking

### 🎭 Real-Life Scenarios
Five immersive scenario challenges that put the user in authentic Dubai situations:
1. The Business Meeting (Arabic coffee hospitality)
2. The Mall Encounter (dress code enforcement)
3. The Social Media Post (freedom of expression limits)
4. The Iftar Invitation (Ramadan dining etiquette)
5. The Souk Negotiation (bargaining honor system)

### 📊 Quick Reference
A tabbed reference dashboard with:
- 🚨 **Critical Rules** — behaviors that can result in arrest or deportation
- 💰 **Fines & Penalties** — 14 common offenses with exact fine amounts
- 📞 **Emergency Numbers** — 10 essential Dubai emergency contacts
- 🗓️ **Holiday Calendar** — UAE public holidays for 2026

### 🔍 Search
Instant full-text search across all etiquette sections and quiz questions. Includes popular search shortcuts for common terms like "handshake", "Ramadan", "dress code", "alcohol", and "photography".

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Framework** | [Streamlit](https://streamlit.io/) ≥ 1.45 |
| **Language** | Python 3.12 |
| **Styling** | Custom CSS (embedded in `main.py`) |
| **Fonts** | Cinzel, Noto Sans Arabic, Poppins (Google Fonts) |
| **State** | Streamlit Session State |
| **Deployment** | Streamlit Community Cloud |

> **No external API calls, no databases, no authentication required.** The entire app runs from a single `main.py` file with zero heavy dependencies.

---

## 📁 Project Structure

```
Dubai_Culture/
├── main.py                  # Main Streamlit application (all logic + UI)
├── requirements.txt         # Python dependencies for Streamlit Cloud
├── pyproject.toml           # Python project metadata
├── .python-version          # Python version pin (3.12)
├── .gitignore               # Git ignore rules
├── .streamlit/
│   └── config.toml          # Streamlit theme & server configuration
└── README.md                # This file
```

---

## 🖥️ Local Setup

### Prerequisites
- Python 3.12+
- `pip` or `uv` package manager

### Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/your-username/Dubai_Culture.git
cd Dubai_Culture

# 2. Create a virtual environment
python -m venv .venv

# Activate on Windows
.venv\Scripts\activate

# Activate on macOS/Linux
source .venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the app
streamlit run main.py
```

The app will open at **http://localhost:8501** in your browser.

### Using `uv` (faster alternative)

```bash
uv sync
uv run streamlit run main.py
```

---

## 🚀 Deploy to Streamlit Cloud

Deploying to [streamlit.app](https://streamlit.app) is free and takes under 5 minutes.

### Step-by-Step

1. **Push to GitHub**
   ```bash
   git add .
   git commit -m "Initial commit: Dubai Culture Compass"
   git push origin main
   ```

2. **Go to [share.streamlit.io](https://share.streamlit.io)**
   - Sign in with your GitHub account

3. **Click "New app"**
   - **Repository:** `your-username/Dubai_Culture`
   - **Branch:** `main`
   - **Main file path:** `main.py`

4. **Click "Deploy!"**
   - Streamlit Cloud automatically installs `requirements.txt`
   - Your app will be live at `https://your-app-name.streamlit.app`

### Deployment Checklist

- [x] `requirements.txt` is populated with `streamlit>=1.45.0`
- [x] `main.py` is at the repository root
- [x] `.streamlit/config.toml` sets the dark theme
- [x] No local-only file paths or environment variables required
- [x] No external API keys or secrets needed
- [x] `.gitignore` excludes `.venv/` and `__pycache__/`

---

## 🕌 Cultural Topics Covered

<details>
<summary><strong>🤝 Social Etiquette</strong></summary>

- Greetings & Introductions (verbal, handshakes, titles)
- Body Language & Gestures (foot position, pointing, eye contact)
- Hospitality & Home Visits (Majlis, Gahwa coffee, gift-giving)

</details>

<details>
<summary><strong>👔 Dress Code</strong></summary>

- Public Spaces & Malls (shoulders, knees, prohibited items)
- Workplace Attire (business formal, Ramadan adjustments)
- Religious Sites (mosque requirements, footwear)

</details>

<details>
<summary><strong>🌙 Ramadan Etiquette</strong></summary>

- Daytime Fasting Rules (no public eating, designated areas, fines)
- Business During Ramadan (hours, no working lunches, greetings)
- Iftar & Evening Traditions (invitations, arrival time, food customs)

</details>

<details>
<summary><strong>🚶 Public Behavior</strong></summary>

- Public Displays of Affection (legal consequences)
- Language & Temper Control (swearing, online behavior)
- Alcohol & Public Intoxication (licensed venues, DUI zero tolerance)

</details>

<details>
<summary><strong>💼 Business Etiquette</strong></summary>

- Work Culture & Schedule (Sunday–Thursday work week)
- Building Business Relationships (relationship-first culture)
- Negotiations & Contracts (face-saving, wasta, written agreements)

</details>

<details>
<summary><strong>🏛️ Political Sensitivities</strong></summary>

- Speech & Expression Restrictions (rulers, Islam, social media)
- Photography Restrictions (government buildings, drones, people)
- Legal Compliance Essentials (drugs, prescription meds, debt, defamation)

</details>

<details>
<summary><strong>🎭 Traditional & Cultural</strong></summary>

- The Majlis Tradition (seating, gender separation, duration)
- Souks & The Art of Bargaining (starting offers, tea ritual, honor)
- Festivals & National Celebrations (Eid, National Day, Islamic New Year)

</details>

<details>
<summary><strong>🍽️ Dining Etiquette</strong></summary>

- Traditional Dining Rules (right hand, communal dishes, finishing plate)
- Tipping & Payment Customs (restaurants, cafes, taxis, hotels, valet)

</details>

<details>
<summary><strong>🚗 Transportation</strong></summary>

- Dubai Metro Rules (no eating/drinking, Women & Children cabin, Gold Class)
- Driving & Taxi Etiquette (seatbelts, speed limits, official services)

</details>

---

## 🤝 Contributing

Contributions, corrections, and suggestions are warmly welcome!

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/add-new-topic`
3. Make your changes to `main.py`
4. Commit: `git commit -m "Add: new etiquette section for [topic]"`
5. Push and open a Pull Request

Please ensure all cultural information is accurate and sourced from official UAE government guidance or reputable references.

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

---

## ⚠️ Disclaimer

The information in this application is provided for **educational purposes only** and reflects general cultural norms and legal guidelines as of 2025–2026. Laws and regulations in the UAE can change. Always verify current rules through official UAE government channels or legal counsel before traveling or relocating to Dubai.

**Key official resources:**
- [UAE Government Portal](https://u.ae/en)
- [Dubai Tourism](https://www.visitdubai.com)
- [Dubai Police](https://www.dubaipolice.gov.ae)
- [Federal Authority for Identity, Citizenship, Customs & Port Security](https://icp.gov.ae)

---

<div align="center">

Built with ❤️ for cultural understanding

🕌 *Respect the culture. Embrace the experience.* 🕌

</div>
