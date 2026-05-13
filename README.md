# 💱 Currency Converter App

A modern real-time Currency Converter desktop application built using Python and PyQt5.  
The application fetches live exchange rates using the ExchangeRate API and converts currencies instantly with a clean dark-themed user interface.

---

## ✨ Features

- 🌍 Real-time currency conversion
- 💱 Multiple currency support
- ⚡ Fast API-based exchange rates
- 🎨 Modern dark-themed UI
- ⚠️ Robust error handling
- 🔐 Secure API key storage using `.env`
- 🖥️ Desktop application built with PyQt5

---

## 🛠️ Technologies Used

- Python
- PyQt5
- Requests
- python-dotenv
- ExchangeRate API

---

## 📦 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/currency-converter.git

cd currency-converter
```

---

### 2. Create Virtual Environment (Optional)

```bash
python -m venv .venv
```

Activate virtual environment:

#### Windows

```bash
.venv\Scripts\activate
```

#### Linux / Mac

```bash
source .venv/bin/activate
```

---

### 3. Install Dependencies

```bash
pip install PyQt5 requests python-dotenv
```

---

## 🔑 API Setup

Get your free API key from:

[ExchangeRate API](https://www.exchangerate-api.com?utm_source=chatgpt.com)

Create a `.env` file in the project root:

```env
API_KEY=your_api_key_here
```

---

## 🚫 .gitignore

Create a `.gitignore` file:

```gitignore
.env
__pycache__/
```

---

## ▶️ Run the Application

```bash
python main.py
```

---

## 📷 Features Preview

- Convert currencies instantly
- Live exchange rates
- Clean modern interface
- Error handling for:
  - Invalid API key
  - No internet connection
  - Timeout errors
  - Invalid input

---

## 📁 Project Structure

```bash
currency-converter/
│
├── main.py
├── .env
├── .gitignore
├── README.md
└── .venv/
```

---

## 💡 Supported Currencies

- USD
- INR
- EUR
- JPY

You can easily add more currencies.

---

## 🚀 Future Improvements

- 🔄 Swap currency button
- 🌍 Country flags
- 📈 Exchange rate history graphs
- 🌙 Dark/Light theme toggle
- ⭐ Favorite currencies
- 🧮 Auto conversion while typing

---

## 👨‍💻 Author

Harsha KR

---

## ⭐ GitHub Repository Description

```text
Real-time Currency Converter desktop application built with Python, PyQt5, and ExchangeRate API.
```
