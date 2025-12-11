
# 📈 Stock Portfolio Tracker — Python Project

This is a simple **Python-based Stock Portfolio Tracker** created as part of my **CodeAlpha Internship**.
The program allows users to enter stock names and quantities, calculates the total investment using predefined stock prices, and optionally saves a report to a text file.

---

## 🚀 Features

* Predefined stock price list (AAPL, TSLA, AMZN, etc.)
* User inputs stock name and quantity
* Validates incorrect inputs
* Calculates total investment value
* Displays final portfolio summary
* Option to save the result in `portfolio_report.txt`

---

## 📂 Project Structure

```
stock_portfolio/
├─ main.py
├─ data.py
├─ portfolio.py
├─ utils.py
├─ requirements.txt
└─ README.md
```

---

## 🛠️ Technologies Used

* Python
* Dictionaries
* Input/Output handling
* Basic arithmetic

---

## ▶️ How to Run This Project

### 1️⃣ Create & activate a virtual environment (optional)

**Windows (PowerShell):**

```bash
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**Mac/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2️⃣ Run the project

```bash
python main.py
```

---

## 🧪 Example Usage

```
Enter stock symbol: AAPL
Enter quantity: 3
✔️ Added 3 shares of AAPL.

Enter stock symbol: TSLA
Enter quantity: 2
✔️ Added 2 shares of TSLA.

============ FINAL PORTFOLIO ============
AAPL: 3 shares
TSLA: 2 shares

💰 Total Investment Value = $1140
Save report to file? (y/n): y
📄 Report saved to portfolio_report.txt
```

---

## 📘 About This Project

This project helped me practice:

* Python functions
* Dictionaries
* Modular programming
* Input validation
* File handling

---


