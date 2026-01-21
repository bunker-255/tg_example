# Crypto Wallet Bot Template 🤖

A Telegram Bot template simulating a cryptocurrency wallet service. Features balance checking, deposit simulation (manual admin verification), and withdrawal requests.

## 🚀 Features

*   **Wallet System:** Users have balances and can check their history.
*   **Deposit Flow:** Users submit a Transaction ID (TrID). Admins manually verify and approve/reject the deposit.
*   **Withdrawal Flow:** Users request a withdrawal. Admins approve or deny the request.
*   **Admin Panel:** A Telegram Group acts as the admin interface for processing requests.
*   **State Management:** Robust FSM (Finite State Machine) using SQLite to handle user flows.

## 🛠 Tech Stack

*   **Python 3.x**
*   **[pyTelegramBotAPI (Telebot)](https://github.com/eternnoir/pyTelegramBotAPI)**
*   **SQLite3**

## 📂 Project Structure

```
.
├── main.py             # Entry point (Handlers & Routing)
├── data.db             # SQLite Database (Auto-generated)
├── TOKEN               # Bot Token File (Not committed)
├── src/
│   ├── stg.py          # Business Logic & Controllers
│   ├── models.py       # Database Models (ORM)
│   ├── locale.py       # Localization & Text helpers
│   └── BASE/
│       ├── tg_connection.py    # Bot connection setup
│       └── data_connection.py  # DB connection setup
```

## ⚙️ Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/bunker-255/tg_example.git
    cd tg_example
    ```

2.  **Set up Virtual Environment:**
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Linux/Mac
    source .venv/bin/activate
    ```

3.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configuration:**
    Create a file named `TOKEN` in the root directory and paste your Telegram Bot API token inside (no spaces, no newlines).
    ```text
    123456789:ABCdefGHIjklMNOpqrsTUVwxyz
    ```

5.  **Run the Bot:**
    ```bash
    python main.py
    ```
    The database `data.db` will be initialized automatically on the first run.

## 📖 Usage Guide

### User Commands
*   `/start` - Initialize profile and open the main menu.

### Admin Setup
1.  Create a Telegram Group for admins.
2.  Add the bot to the group.
3.  Promote the bot to Admin.
4.  Send the command `/set_admin_group` in the group chat.
    *   *This links the group as the control center for verification requests.*

## 🛡 License

This project is open-source.
