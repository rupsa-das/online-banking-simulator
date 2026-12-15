# 🏦 SecureBank — Banking Management System

A full-stack **Banking Management System** built using **Python, Flask, MySQL, SQLAlchemy, HTML, CSS, and Jinja2**.

The application provides a simulated banking environment where customers can create accounts, securely log in, view their account balance on request, deposit money, withdraw money, transfer money to other customers by account number, and track their complete transaction history.

This project was developed to demonstrate practical skills in **Python backend development, Flask, relational database management, authentication, session handling, SQLAlchemy ORM, CRUD operations, atomic transaction processing, and frontend web development**.

> ⚠️ **Note:** This is an educational banking simulation and is not intended for processing real financial transactions.

---

# 📌 Project Overview

The **SecureBank Banking Management System** is a web-based banking application designed to simulate the basic operations performed by a customer in a banking environment.

The system allows a registered customer to:

* Create a bank account with an automatically generated account number
* Log in using their credentials
* Access a personalized dashboard
* View their current account balance through a dedicated Check Balance page
* Deposit money
* Withdraw money
* Transfer money to another SecureBank customer using their account number
* View transaction history (including sent and received transfers)
* Read help and FAQs
* Log out securely

The application uses **Flask** as the backend web framework and **MySQL** as the relational database.

**SQLAlchemy** is used as the ORM layer to communicate with the MySQL database.

---

# ✨ Key Features

## 🏠 1. Home Page

The home page introduces SecureBank to visitors.

It contains:

* A navigation bar with Login and Register options
* A hero section with a debit card preview
* A features section describing the main banking operations
* A security section
* A call-to-action to create an account
* A footer with quick links

Logged-in customers are taken to their dashboard through the Login option, and logging out returns them to this page.

---

## 👤 2. Customer Registration

Customers can register themselves through the registration page.

The registration process collects the required customer information and creates a record in the MySQL database.

### Registration functionality includes:

* Full name
* Email
* Password and password confirmation
* Automatic account number generation (for example `ACC100001`)
* Password hashing before storage
* Duplicate email checking

After successful registration, the customer can log in to their account.

---

## 🔐 3. Customer Login

Registered customers can log in through the login page.

The system verifies the provided credentials against the stored password hash before allowing access to the banking dashboard.

After successful authentication, a Flask session is created to identify the logged-in customer.

Unauthorized users cannot directly access protected banking pages.

---

## 📊 4. Customer Dashboard

The dashboard is the main page available after login.

It provides an overview of the customer's banking account.

The dashboard displays:

* A welcome message with the customer's name
* Account number
* Email address
* A **Check Balance** button
* A debit card graphic showing the customer's name and the last four digits of the account number
* A Need Help card linking to the FAQs

The account balance is intentionally not displayed on the dashboard. Navigation to Deposit, Withdraw, Transfer, and Transactions is available through the sidebar.

---

## 💰 5. Check Balance

The current balance is shown only on its own page.

```text
Customer clicks Check Balance on the dashboard
                  ↓
        Balance page opens
                  ↓
 Balance and Back to Dashboard button are shown
                  ↓
 Returning to the dashboard hides the balance again
```

This keeps the balance out of sight when the dashboard is open on a shared screen.

---

## 💵 6. Deposit Money

Customers can deposit money into their accounts.

The deposit process follows this workflow:

```text
Customer enters amount
        ↓
Validate amount
        ↓
Amount valid and greater than zero?
        ↓
Update customer balance
        ↓
Create transaction record
        ↓
Save changes to MySQL
        ↓
Return to dashboard
```

If the amount is empty, not a number, zero, or negative, the same page reloads with a red error message and no change is made to the balance.

### Example

If the customer's current balance is:

```text
₹10,000
```

and they deposit:

```text
₹5,000
```

the new balance becomes:

```text
₹15,000
```

A corresponding deposit transaction is also stored in the transaction table.

---

## 💸 7. Withdraw Money

Customers can withdraw money from their account.

Before processing a withdrawal, the system checks whether the customer has sufficient funds.

### Withdrawal workflow

```text
Customer enters withdrawal amount
              ↓
       Validate amount
              ↓
     Check current balance
              ↓
       ┌──────┴──────┐
       ↓             ↓
 Sufficient      Insufficient
   balance          balance
       ↓             ↓
 Process          Show error
 withdrawal      "Insufficient balance."
       ↓
 Update balance
       ↓
 Create transaction
       ↓
 Save to MySQL
```

### Example

Current balance:

```text
₹20,000
```

Withdrawal:

```text
₹7,000
```

Remaining balance:

```text
₹13,000
```

If a customer attempts to withdraw more than their available balance, the system rejects the transaction.

---

## 🔁 8. Transfer Money

Customers can transfer money from their own account to another registered SecureBank customer by entering the recipient's **account number** (for example `ACC100002`).

A transfer affects **two accounts at once**, so the sender's debit, the recipient's credit, and both transaction records are saved together as a single database transaction.

### Transfer validation

Before a transfer is processed, the system checks that:

* The customer is logged in
* The amount is a valid number greater than zero
* The recipient account number exists
* The recipient is **not** the sender (no self-transfers)
* The sender has sufficient balance

Each failed check reloads the page with a clear error message and leaves every balance unchanged.

### Transfer workflow

```text
Sender enters recipient account number and amount
              ↓
       Validate amount
              ↓
  Find recipient by account number
              ↓
      ┌───────┴────────┐
      ↓                ↓
 Recipient          Recipient
  found            not found / self
      ↓                ↓
 Check sender        Show error
   balance
      ↓
 ┌────┴─────┐
 ↓          ↓
Sufficient  Insufficient
 balance     balance
 ↓              ↓
 Debit        Show error
 sender
 ↓
 Credit recipient
 ↓
 Create transaction record for sender
 ↓
 Create transaction record for recipient
 ↓
 Commit to MySQL
```

### Example

Before the transfer:

```text
Customer A (ACC100001) → ₹20,000
Customer B (ACC100002) → ₹10,000
```

Customer A transfers ₹5,000 to `ACC100002`.

After the transfer:

```text
Customer A (ACC100001) → ₹15,000
Customer B (ACC100002) → ₹15,000
```

Both customers receive a transaction record. Customer A sees a **Money Transferred** entry and Customer B sees a **Money Received** entry.

---

## 📜 9. Transaction History

Every successful banking operation is recorded in the database.

Customers can access their transaction history through the transactions page.

Transaction information includes:

* Transaction type
* Transaction amount
* Balance after the transaction
* Transaction date and time (shown in IST)
* The other account involved (for transfers)

Example:

| Type              |  Amount | Description                          |
| ----------------- | ------: | ------------------------------------ |
| Money Deposited   |  ₹5,000 | Funds added to your account          |
| Money Withdrawn   |  ₹2,000 | Funds withdrawn from your account    |
| Money Transferred |  ₹3,000 | Money transferred to account ACC100002 |
| Money Received    |  ₹1,500 | Money received from account ACC100003  |

Deposits and received transfers are shown with a plus sign, and withdrawals and sent transfers with a minus sign.

---

## ❓ 10. Help and FAQs

The FAQ page answers common questions about depositing, withdrawing, transferring, checking the balance, viewing transactions, and why a request may be rejected.

It is reached from the Need Help card on the dashboard.

---

## 🚪 11. Logout

Customers can log out of their account using the logout functionality.

The Flask session is cleared so that the authenticated account is no longer accessible through the current session, and the customer is returned to the home page.

---

# 🛠️ Technology Stack

## Backend

* **Python**
* **Flask**
* **SQLAlchemy**
* **Flask-SQLAlchemy**
* **Werkzeug** (password hashing)

## Frontend

* **HTML5**
* **CSS3**
* **Jinja2 Templates**

## Database

* **MySQL**

## Version Control

* **Git**
* **GitHub**

## Development Environment

* VS Code
* Python Virtual Environment

---

# 🏗️ Application Architecture

The project follows a modular Flask application structure.

```text
online-banking-simulator/
│
├── app.py
├── config.py
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   └── transaction.py
│
├── routes/
│   ├── __init__.py
│   ├── auth.py
│   ├── customer.py
│   └── admin.py
│
├── templates/
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── check_balance.html
│   ├── deposit.html
│   ├── withdraw.html
│   ├── transfer.html
│   ├── transactions.html
│   └── faq.html
│
├── static/
│   └── css/
│       ├── style.css
│       └── images/
│           └── doodle-patterns.png
|
├── requirements.txt
│
├── .gitignore
│
└── README.md
```

---

# 🧩 Project Components

## `app.py`

The main Flask application entry point.

It is responsible for:

* Creating the Flask application
* Configuring the application
* Connecting SQLAlchemy
* Registering blueprints
* Serving the home page and the dashboard
* Starting the development server

---

## `routes/`

Routes are grouped into blueprints:

* `auth.py` — registration, login, and logout
* `customer.py` — deposit, withdraw, transfer, transactions, check balance, and FAQs
* `admin.py` — administrative routes

---

## 👤 User Model

The User model represents customers of the banking system.

It is responsible for storing customer-related information in MySQL.

A user record contains:

```text
User
├── ID
├── Full name
├── Email
├── Password (hashed)
├── Account number
└── Balance
```

The User model is used whenever the application needs to:

* Create a customer
* Authenticate a customer
* Retrieve account information
* Update account balance
* Look up a transfer recipient by account number

---

## 💳 Transaction Model

The Transaction model stores banking operations performed by customers.

A transaction is associated with a specific customer.

Supported transaction types:

* `DEPOSIT`
* `WITHDRAW`
* `TRANSFER` (sender's record)
* `TRANSFER_IN` (recipient's record)

Each record also stores the amount, the customer's balance after the transaction, the related account number for transfers, and the date and time.

Conceptually:

```text
User
 │
 │ 1
 │
 │ N
 ▼
Transaction
```

This represents a **one-to-many relationship**:

> One customer can have many transactions.

A single transfer produces **two** transaction rows: one `TRANSFER` row for the sender and one `TRANSFER_IN` row for the recipient.

---

# 🗄️ MySQL Database

The project uses **MySQL** as its relational database.

The database stores:

* Customer accounts
* Hashed customer credentials
* Account numbers
* Account balances
* Transaction records (deposits, withdrawals, and transfers)

Using MySQL makes the application suitable for learning how real-world web applications interact with relational databases.

---

# 🔗 Database Relationship

The major relationship in the application is:

```text
             ┌─────────────────────┐
             │        USER         │
             ├─────────────────────┤
             │ id                  │
             │ full_name           │
             │ email               │
             │ password            │
             │ account_number      │
             │ balance             │
             └──────────┬──────────┘
                        │
                        │ 1
                        │
                        │ N
                        ▼
             ┌─────────────────────┐
             │     TRANSACTION     │
             ├─────────────────────┤
             │ id                  │
             │ user_id             │
             │ transaction_type    │
             │ amount              │
             │ balance_after       │
             │ related_account     │
             │ created_at          │
             └─────────────────────┘
```

The `user_id` in the transaction table associates each transaction with its corresponding customer.

---

# 🔄 Complete Application Flow

The overall application flow is:

```text
                    START
                      │
                      ▼
              ┌───────────────┐
              │   Home Page   │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │  Registration │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │     Login     │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │   Dashboard   │
              └───────┬───────┘
                      │
   ┌──────────┬───────┼────────┬──────────────┬────────┐
   │          │       │        │              │        │
   ▼          ▼       ▼        ▼              ▼        ▼
Deposit   Withdraw Transfer Transactions  Check Balance FAQs
   │          │       │
   ▼          ▼       ▼
Update     Update   Debit sender +
Balance    Balance  Credit recipient
   │          │       │
   └──────────┴───┬───┘
                  │
                  ▼
         Create Transaction(s)
                  │
                  ▼
                MySQL
```

---

# 💻 Main Routes

The application contains routes for the major banking operations.

| Route            | Method     | Purpose                                  |
| ---------------- | ---------- | ---------------------------------------- |
| `/`              | GET        | Home page                                |
| `/register`      | GET / POST | Customer registration                    |
| `/login`         | GET / POST | Customer authentication                  |
| `/dashboard`     | GET        | Customer dashboard                       |
| `/check-balance` | GET        | Display the current balance              |
| `/deposit`       | GET / POST | Deposit money                            |
| `/withdraw`      | GET / POST | Withdraw money                           |
| `/transfer`      | GET / POST | Transfer money to another account number |
| `/transactions`  | GET        | Transaction history                      |
| `/faq`           | GET        | Help and FAQs                            |
| `/logout`        | GET        | Logout customer                          |

---

# 🔒 Authentication & Security

The application implements authentication and access control.

Security-related functionality includes:

### Password Hashing

Passwords are hashed with Werkzeug (`generate_password_hash`) before being stored, and login compares the typed password against the hash with `check_password_hash`. Plain-text passwords are never saved.

### Session Management

Flask sessions are used to maintain the logged-in customer's state.

### Protected Pages

Banking pages such as:

* Dashboard
* Check Balance
* Deposit
* Withdrawal
* Transfer
* Transactions
* FAQs

are only accessible to authenticated customers. Logged-out visitors are redirected to the login page.

### Balance Privacy

The balance is not shown on the dashboard, the transaction summary, or the Deposit, Withdraw, and Transfer pages. It appears only on the Check Balance page.

### Balance Validation

Withdrawals and transfers are checked against the customer's available balance.

### Safe Transfers

* Self-transfers are rejected.
* Transfers to non-existent account numbers are rejected.
* Amounts must be positive.
* The debit, credit, and both transaction records are committed together, so money is never created or lost.

### Input Validation

Amounts are parsed as `Decimal` and rejected if they are empty, non-numeric, not finite, zero, or negative. Errors are shown in the page's own error box instead of the browser's default pop-up.

### Database Operations

SQLAlchemy is used to interact with MySQL instead of manually constructing SQL queries throughout the application, which also protects against SQL injection.

> For a production banking application, additional security measures such as CSRF protection, HTTPS, rate limiting, multi-factor authentication, audit logging, row-level locking for concurrent transfers, and stronger authorization controls would be required.

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone https://github.com/rupsa-das/online-banking-simulator.git
```

Move into the project:

```bash
cd online-banking-simulator
```

---

## 🐍 2. Create a Virtual Environment

On Linux/macOS:

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

On Windows:

```bash
python -m venv venv
```

Activate:

```bash
venv\Scripts\activate
```

---

## 📦 3. Install Dependencies

Install all required Python packages:

```bash
pip install -r requirements.txt
```

---

## 🗄️ 4. Configure MySQL

Make sure MySQL is installed and running.

Create a database for the project.

For example:

```sql
CREATE DATABASE banking_system;
```

Then configure the application's MySQL connection according to the configuration used in the project (`config.py`).

A typical SQLAlchemy MySQL connection looks like:

```text
mysql+pymysql://USERNAME:PASSWORD@localhost/banking_system
```

Replace:

```text
USERNAME
PASSWORD
```

with your local MySQL credentials.

---

## 🔑 5. Configure Environment Variables

If the project uses a `.env` file, create one in the project root.

Example:

```env
SECRET_KEY=your-secret-key

DATABASE_URL=mysql+pymysql://username:password@localhost/banking_system
```

> Never upload your `.env` file or real database credentials to GitHub.

Add it to `.gitignore`:

```gitignore
.env
```

---

## ▶️ 6. Run the Application

Start the Flask application:

```bash
python app.py
```

The application should start on:

```text
http://127.0.0.1:5000
```

Open the address in your browser.

---

# 🧪 Testing the Application

After starting the application, test the following workflow.

## Test 1 — Create Account

1. Open the registration page.
2. Enter customer details.
3. Submit the registration form.
4. Verify that the account is created and an account number such as `ACC100001` is generated.

---

## Test 2 — Registration Errors

1. Register with two different passwords.
2. Register with an email that is already in use.
3. Verify that each attempt is rejected.

---

## Test 3 — Login

1. Open the login page.
2. Enter the registered credentials.
3. Submit the form.
4. Verify that the dashboard opens.
5. Try a wrong password and verify that login is rejected.

---

## Test 4 — Protected Pages

1. Log out.
2. Open `/dashboard`, `/deposit`, or `/transactions` directly.
3. Verify that the login page opens instead.

---

## Test 5 — Check Balance

After login:

1. Open the dashboard and confirm that no balance is shown.
2. Click **Check Balance**.
3. Verify that the balance matches the database.
4. Click **Back to Dashboard** and confirm the balance is hidden again.

---

## Test 6 — Deposit

1. Open Deposit.
2. Enter a valid amount.
3. Submit.
4. Open Check Balance and verify the balance increased.
5. Open Transactions.
6. Verify that a deposit transaction was created.

---

## Test 7 — Withdrawal

1. Open Withdraw.
2. Enter an amount lower than the current balance.
3. Submit.
4. Verify that the balance decreases.
5. Check the transaction history.

---

## Test 8 — Insufficient Balance

Try withdrawing more money than the current account balance.

The application should show "Insufficient balance." and prevent the account from going into an invalid negative balance.

---

## Test 9 — Invalid Amounts

On the Deposit, Withdraw, and Transfer pages, submit each of the following:

1. An empty amount
2. Text such as `abc` or `NaN`
3. Zero
4. A negative number

Every one should be rejected with a red error message and no change to any balance.

---

## Test 10 — Successful Transfer

1. Register two customers (for example, Customer A and Customer B).
2. Deposit money into Customer A's account.
3. Log in as Customer A and open Transfer.
4. Enter Customer B's account number as the recipient and a valid amount.
5. Submit.
6. Verify Customer A's balance decreases by the transferred amount.
7. Log in as Customer B and verify the balance increased by the same amount.
8. Check both transaction histories for a **Money Transferred** and a **Money Received** entry.

---

## Test 11 — Invalid Transfers

Try each of the following. Every one should be rejected with no change to any balance:

1. Transferring more than the available balance
2. Transferring to an account number that does not exist
3. Transferring to your own account number

---

## Test 12 — Logout

1. Click Logout.
2. Verify that the home page opens.
3. Verify that protected pages can no longer be opened.

---

# 🚀 Future Enhancements

The current system implements the core banking workflow, including account numbers and money transfers, but it can be expanded significantly.

## 🔐 Advanced Authentication

Future versions could include:

* Email verification
* Password reset
* OTP authentication
* Two-factor authentication
* Account lockout after repeated failed logins
* CSRF protection

---

## 🔁 Transfer Improvements

The transfer feature could be extended with:

* Transfer confirmation step before processing
* Optional transfer notes / remarks
* Daily transfer limits
* Saved beneficiaries
* Scheduled and recurring transfers
* Transfer receipts
* Row-level locking for simultaneous transfers

---

## 👨‍💼 Admin Dashboard

An administrative interface could be extended.

Admins could:

* View all customers
* View all transactions
* Search customers
* Search transactions
* Disable accounts
* Monitor suspicious activity
* Generate reports

---

## 📊 Banking Analytics

The dashboard could include visual statistics such as:

* Monthly deposits
* Monthly withdrawals
* Transfers sent and received
* Total transactions
* Spending patterns
* Account activity

Charts could be implemented using JavaScript charting libraries.

---

## 🔎 Transaction Search and Filters

The transactions page could support:

* Filtering by type (deposit, withdrawal, transfer)
* Filtering by date range
* Searching by account number

---

## 📄 Bank Statement

Users could download their transaction history as:

* PDF
* CSV
* Excel

---

## 📱 Mobile Optimization

The layout adapts to smaller screens and could be further optimized for:

* Tablet
* Mobile

---

## 🌐 Production Deployment

The application can eventually be deployed using:

* Render
* Railway
* AWS
* Google Cloud
* Azure

For production use, the application should use:

* MySQL or PostgreSQL on a managed host
* HTTPS
* Environment variables
* Production WSGI server
* Secure secret management
* Proper database migrations
* Logging and monitoring

---

# 📚 Learning Objectives

This project helped demonstrate practical understanding of:

### Python

* Functions
* Classes
* Modules
* Exception handling
* Decimal arithmetic for money
* Database interaction

### Flask

* Application setup
* Routing
* Blueprints
* Request handling
* Sessions
* Redirects
* Templates
* Jinja2

### Database

* MySQL
* Relational database design
* Tables
* Primary keys
* Foreign keys
* Relationships
* SQLAlchemy ORM
* CRUD operations
* Atomic transactions, commits, and rollbacks (multi-account transfers)

### Security

* Password hashing
* Session-based authentication
* Access control
* Input validation

### Frontend

* HTML5
* CSS3
* CSS variables for a consistent colour scheme
* Forms
* Jinja templates
* Responsive UI

### Software Development

* Project structure
* Virtual environments
* Dependency management
* Git
* GitHub
* Collaboration
* Debugging

---

# 🔧 Git & GitHub

This project is maintained using Git.

To get the latest version:

```bash
git pull
```

After making changes:

```bash
git add .
```

Create a commit:

```bash
git commit -m "Describe your change"
```

Push the changes:

```bash
git push
```

---

# 📁 Important Files

| File / Folder      | Purpose                                                              |
| ------------------ | -------------------------------------------------------------------- |
| `app.py`           | Main Flask application                                               |
| `config.py`        | Application and database configuration                              |
| `models/`          | Database models                                                      |
| `user.py`          | Customer/user model                                                  |
| `transaction.py`   | Transaction model                                                    |
| `routes/`          | Route handlers: `auth.py`, `customer.py`, and `admin.py`             |
| `templates/`       | HTML/Jinja pages                                                     |
| `static/css/`      | Stylesheet for all pages                                             |
| `static/images/`   | Background pattern image                                             |
| `requirements.txt` | Python dependencies                                                  |
| `.gitignore`       | Prevents sensitive/unnecessary files from being committed            |
| `README.md`        | Project documentation                                                |

---

# ⚠️ Security Disclaimer

This application is intended for **educational and portfolio purposes**.

It is **not a production banking system**.

Do not use:

* Real banking credentials
* Real account numbers
* Real financial information
* Real payment credentials
* Production customer data

A real banking platform requires extensive security, compliance, auditing, encryption, fraud detection, access control, and regulatory requirements.

---

# 👨‍💻 Author

## Rupsa Das

### GitHub

https://github.com/rupsa-das

### Project Repository

https://github.com/rupsa-das/online-banking-simulator

---

# 🤝 Contributors

Thanks to everyone who contributed to this project:

| Contributor | GitHub |
| ----------- | ------ |
| Ritureema Acharya | [@RitureemaAcharya](https://github.com/RitureemaAcharya) |
| Rupali Shree | [@ruposhree04](https://github.com/ruposhree04) |
| Sampurna Dey | [@sampurna06dey](https://github.com/sampurna06dey) |

---

# ⭐ Project Highlights

This project demonstrates a complete backend-driven web application with:

```text
Python
   +
Flask
   +
SQLAlchemy
   +
MySQL
   +
HTML/CSS
   +
Jinja2
   +
Authentication
   +
Password Hashing
   +
Database Management
   +
Account Numbers
   +
Banking Transactions
   +
Money Transfers
```

The project can serve as a foundation for developing a more advanced financial management platform.

---

# 📜 License

This project is intended primarily for educational and portfolio purposes.

You are free to study, modify, and extend the project for learning and development.