# Project Overview

This project is a **Telegram Bot** simulating a cryptocurrency wallet service. It allows users to check their balance, "buy" coins (by submitting transaction IDs for manual admin verification), and request withdrawals. The system relies on a group of admins to approve or reject buy/withdraw requests.

## Tech Stack

*   **Language:** Python
*   **Framework:** `pyTelegramBotAPI` (Telebot)
*   **Database:** SQLite3
*   **Architecture:** Modular design with separated logic (`stg.py`), models (`models.py`), and infrastructure (`src/BASE/`).

# Setup & Installation

1.  **Prerequisites:** Python 3.x installed.
2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```
3.  **Configuration:**
    *   Ensure a file named `TOKEN` exists in the root directory and contains your Telegram Bot API token.
4.  **Run the Bot:**
    ```bash
    python main.py
    ```
    *   On the first run, the database (`data.db`) will be automatically initialized with the required tables.

# Architecture & Key Files

## Directory Structure

*   `main.py`: **Entry Point.** Handles Telegram event listeners (commands, text messages, callback queries) and routes them to the appropriate logic in `stg.py`.
*   `src/`:
    *   `stg.py`: **Controller/Logic.** Contains the core business logic for user interactions, state transitions, and admin operations.
    *   `models.py`: **Data Models.** ORM-like wrappers for database tables (`User`, `Wallet`, `Stage`, `AppSettings`, `Language`, `Admins`, `BalanceHistory`).
    *   `locale.py`: **Localization.** Helper functions for retrieving text strings (`get_content`, `get_button`, `get_error`).
    *   `BASE/`:
        *   `tg_connection.py`: Initializes the `telebot` instance.
        *   `data_connection.py`: Manages SQLite database connections and table creation script (`init_db`).

## Core Concepts

### State Management
The bot uses a **finite state machine** implemented via the database table `stages`.
*   **Storage:** `user_id` -> `stage_string`
*   **Format:** Complex states are stored as pipe-separated strings (e.g., `confirm_tr_id||method||amount`).
*   **Handling:** `main.py` retrieves the current state for text messages to decide how to process input (e.g., expecting a transaction ID vs. a withdrawal amount).

### Admin Workflow
Operations requiring verification are routed to a designated **Admin Group**.
1.  **Setup:** An admin must run `/set_admin_group` in the target group chat to register it as the control center.
2.  **Flow:**
    *   **Deposit:** User submits TrID -> Admin receives message with Approve/Reject buttons -> Admin clicks button -> User notified & Balance updated.
    *   **Withdraw:** User requests amount -> Admin receives request with Allow/Deny buttons -> Admin clicks button -> User notified & Balance updated.

# Database Schema

*   `users`: User profile info.
*   `wallets`: User balances.
*   `stages`: Current user interaction state.
*   `app_settings`: Global configs (e.g., `admin_group_id`).
*   `balance_history`: Logs of balance changes (currently implemented but usage in `stg.py` needs verification).
*   `admins`: (Likely unused or future-proofing) Admin list.
*   `languages`: User language preferences.

# Usage Guide

*   **Start:** `/start` (Private chat) - Initialize user and show main menu.
*   **Admin Setup:** `/set_admin_group` (Group chat) - Set the current group as the admin interface.
