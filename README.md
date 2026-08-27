# SQL Injection (SQLi) Mitigation & Demonstration Lab

A web-based cybersecurity project designed to demonstrate how **SQL Injection (SQLi)** vulnerabilities occur in web applications and how to effectively remediate them using **Parameterized Queries (Prepared Statements)**.

## 📌 Project Overview
- **Language:** Python 3, HTML/CSS
- **Framework:** Flask
- **Database:** SQLite
- **Category:** Web Application Security / Ethical Hacking

## 🔍 Vulnerability Mechanism
In the vulnerable implementation, user inputs are directly concatenated into the SQL statement:
```sql
SELECT * FROM users WHERE username = 'USER_INPUT' AND password = 'USER_INPUT';
```
Entering `' OR '1'='1` manipulates the query logic to evaluate to `TRUE`, successfully bypassing authentication.

## 🛡️ Remediation Strategy
The secure implementation leverages **Prepared Statements (Parameterized Queries)**:
```sql
SELECT * FROM users WHERE username = ? AND password = ?;
```
This forces the database engine to treat user input strictly as parameters/data rather than executable code.

## 🚀 How to Run Locally

1. **Extract the ZIP file & Navigate to project folder:**
   ```bash
   cd sqli-security-lab
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Start the Flask Application:**
   ```bash
   python app.py
   ```

4. **Access the Lab:**
   Open `http://127.0.0.1:5000` in your web browser.

## 🧪 Testing Proof of Concept (PoC)
1. Go to **Vulnerable Authentication**.
2. Input `' OR '1'='1` in the Username field.
3. Observe how authentication is bypassed.
4. Test the exact same payload in **Secure Authentication** to confirm defense effectiveness.
