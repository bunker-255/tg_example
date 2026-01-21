import sqlite3
from datetime import datetime

class Database:
    def __init__(self, db_file='data.db'):
        self.db = sqlite3.connect(db_file)
        self.sql = self.db.cursor()

    def __enter__(self):
        return self.db, self.sql
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        for i in [self.db, self.sql]:
            try:
                i.close()
            except Exception:
                pass

wallet = {
    "btc": "1A1zP1eP5QGefi2DMPTfTL5SLmv7DivfNa",
    "eth": "0x742d35Cc6634C0532925a3b5cFfCfaE1e3fE1e",
    "usdt": "TQ1u5h9vDOMkMtX6f3hXhN3kLBXjg5e4D"
}

def init_db():
    with Database() as (db, sql):
        def users():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS users (
                    user_id TEXT PRIMARY KEY,
                    phone TEXT,
                    status TEXT,
                    last_update TEXT,
                    registered_at TEXT
                )""")
        def wallets():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS wallets (
                    wallet_id TEXT PRIMARY KEY,
                    user_id TEXT,
                    balance TEXT
                )""")
        def balance_history():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS balance_history (
                    id TEXT PRIMARY KEY,
                    wallet_id TEXT,
                    change_amount TEXT,
                    timestamp TEXT
                )""")
        def stages():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS stages (
                    user_id TEXT PRIMARY KEY,
                    stage TEXT
                )""")
        def languages():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS languages (
                    user_id TEXT PRIMARY KEY,
                    language_code TEXT
                )""")
        def app_settings():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS app_settings (
                    setting_key TEXT PRIMARY KEY,
                    setting_value TEXT,
                    status TEXT
                )""")
        def admins():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS admins (
                    user_id TEXT PRIMARY KEY,
                    status TEXT
                )""")
        def app_settings():
            sql.execute(
                """CREATE TABLE IF NOT EXISTS app_settings (
                    setting_key TEXT PRIMARY KEY,
                    setting_value TEXT
                )""")
        
        
        
        for table_func in [users, wallets, balance_history, stages, 
                           languages, app_settings, admins, app_settings]:
            table_func()
        db.commit()

