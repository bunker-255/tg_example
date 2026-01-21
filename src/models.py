from src.BASE.data_connection import Database, init_db


class User:
    def __init__(self, 
                 user_id=None, 
                 phone=None, 
                 status=None, 
                 last_update=None, 
                 registered_at=None):
        self.user_id = user_id
        self.phone = phone
        self.status = status
        self.last_update = last_update
        self.registered_at = registered_at

    def exists(self):
        with Database() as (db, sql):
            if all((self.user_id == None, 
                    self.phone == None,
                    self.status == None)):
                sql.execute("SELECT * FROM users")
            elif self.phone is not None:
                sql.execute("SELECT * FROM users WHERE phone = ?", (self.phone,))
            elif self.status is not None:
                sql.execute("SELECT * FROM users WHERE status = ?", (self.status,))
            elif self.user_id is not None:
                sql.execute("SELECT * FROM users WHERE user_id = ?", (self.user_id,))

            return bool(sql.fetchone())

    def get(self):
        with Database() as (db, sql):
            if self.user_id is not None:
                sql.execute("SELECT * FROM users WHERE user_id = ?", (self.user_id,))
            elif self.phone is not None:
                sql.execute("SELECT * FROM users WHERE phone = ?", (self.phone,))
            elif self.status is not None:
                sql.execute("SELECT * FROM users WHERE status = ?", (self.status,))
            else:
                sql.execute("SELECT * FROM users")

            return [User(row[0], row[1], row[2], row[3], row[4]) for row in sql.fetchall()]
        
    def update(self, column, value, where):
        with Database() as (db, sql):
            sql.execute(
                f"UPDATE users SET {column} = ? WHERE {where[0]} = ?", 
                (value, where[1])
            )
            db.commit()
    
    def insert(self):
        with Database() as (db, sql):
            sql.execute(
                """INSERT INTO users (user_id, phone, status, last_update, registered_at)
                   VALUES (?, ?, ?, ?, ?)""",
                (self.user_id, self.phone, self.status, self.last_update, self.registered_at)
            )
            db.commit()
    
    def delete(self):
        with Database() as (db, sql):
            if self.user_id is not None:
                sql.execute("DELETE FROM users WHERE user_id = ?", (self.user_id,))
            elif self.phone is not None:
                sql.execute("DELETE FROM users WHERE phone = ?", (self.phone,))
            elif self.status is not None:
                sql.execute("DELETE FROM users WHERE status = ?", (self.status,))
            db.commit()


class Wallet:
    def __init__(self, 
                 wallet_id=None, 
                 user_id=None, 
                 balance=None):
        self.wallet_id = wallet_id
        self.user_id = user_id
        self.balance = balance

    def exists(self):
        with Database() as (db, sql):
            if self.wallet_id is not None:
                sql.execute("SELECT * FROM wallets WHERE wallet_id = ?", (self.wallet_id,))
            elif self.user_id is not None:
                sql.execute("SELECT * FROM wallets WHERE user_id = ?", (self.user_id,))
            else:
                sql.execute("SELECT * FROM wallets")

            return bool(sql.fetchone())
    
    def get(self):
        with Database() as (db, sql):
            if self.wallet_id is not None:
                sql.execute("SELECT * FROM wallets WHERE wallet_id = ?", (self.wallet_id,))
            elif self.user_id is not None:
                sql.execute("SELECT * FROM wallets WHERE user_id = ?", (self.user_id,))
            result = sql.fetchone()
            return Wallet(result[0], result[1], result[2]) if result else None
        
    def add(self, value):
        with Database() as (db, sql):
            balance = self.get().balance
            sql.execute(
                "UPDATE wallets SET balance = ? WHERE user_id = ?", 
                (str(int(balance) + int(value)), self.user_id)
            )
            db.commit()

    def subtract(self, value):
        with Database() as (db, sql):
            balance = self.get().balance

            new_balance = int(balance) - int(value)
            if self.wallet_id:
                sql.execute(
                    "UPDATE wallets SET balance = ? WHERE wallet_id = ?", 
                    (str(new_balance), self.wallet_id)
                )
            elif self.user_id:
                sql.execute(
                    "UPDATE wallets SET balance = ? WHERE user_id = ?", 
                    (str(new_balance), self.user_id)
                )
            db.commit()

    def insert(self):
        with Database() as (db, sql):
            sql.execute(
                """INSERT INTO wallets (wallet_id, user_id, balance)
                   VALUES (?, ?, ?)""",
                (self.wallet_id, self.user_id, self.balance)
            )
            db.commit()


class BalanceHistory:
    def __init__(self, 
                 id=None, 
                 wallet_id=None, 
                 change_amount=None, 
                 timestamp=None):
        self.id = id
        self.wallet_id = wallet_id
        self.change_amount = change_amount
        self.timestamp = timestamp

    def insert(self):
        with Database() as (db, sql):
            sql.execute(
                """INSERT INTO balance_history (id, wallet_id, change_amount, timestamp)
                   VALUES (?, ?, ?, ?)""",
                (self.id, self.wallet_id, self.change_amount, self.timestamp)
            )
            db.commit()

    def get(self):
        with Database() as (db, sql):
            if self.wallet_id is not None:
                sql.execute("SELECT * FROM balance_history WHERE wallet_id = ? ORDER BY timestamp DESC", (self.wallet_id,))
            else:
                sql.execute("SELECT * FROM balance_history ORDER BY timestamp DESC")

            return [BalanceHistory(row[0], row[1], row[2], row[3]) for row in sql.fetchall()]
        
    def delete(self):
        with Database() as (db, sql):
            if self.wallet_id is not None:
                sql.execute("DELETE FROM balance_history WHERE wallet_id = ?", (self.wallet_id,))
            db.commit()

    def exists(self):
        with Database() as (db, sql):
            if self.wallet_id is not None:
                sql.execute("SELECT * FROM balance_history WHERE wallet_id = ?", (self.wallet_id,))
            else:
                sql.execute("SELECT * FROM balance_history")

            return bool(sql.fetchone())
    
    def update(self, column, value, where):
        with Database() as (db, sql):
            sql.execute(
                f"UPDATE balance_history SET {column} = ? WHERE {where[0]} = ?", 
                (value, where[1])
            )
            db.commit()

    
class Stage:
    def __init__(self, 
                 user_id=None, 
                 stage=None):
        self.user_id = user_id
        self.stage = stage

    def exists(self):
        with Database() as (db, sql):
            sql.execute("SELECT * FROM stages WHERE user_id = ?", (self.user_id,))
            return bool(sql.fetchone())
        
    def get(self):
        with Database() as (db, sql):
            sql.execute("SELECT * FROM stages WHERE user_id = ?", (self.user_id,))
            row = sql.fetchone()
            if row:
                return row[1]
            return "None"
        
    def update(self, stage):
        with Database() as (db, sql):
            if not self.exists():
                sql.execute(
                    "INSERT INTO stages (user_id, stage) VALUES (?, ?)", 
                    (self.user_id, stage)
                )
                
            else:
                sql.execute(
                    "UPDATE stages SET stage = ? WHERE user_id = ?", 
                    (stage, self.user_id)
                )
            db.commit()


class Language:
    def __init__(self, 
                 user_id=None, 
                 language_code=None):
        self.user_id = user_id
        self.language_code = language_code

    def exists(self):
        with Database() as (db, sql):
            sql.execute("SELECT * FROM languages WHERE user_id = ?", (self.user_id,))
            return bool(sql.fetchone())
        
    def get(self) -> str:
        with Database() as (db, sql):
            sql.execute("SELECT * FROM languages WHERE user_id = ?", (self.user_id,))
            row = sql.fetchone()
            if row:
                return row[1]
            return "en"
        
    def update(self, language_code):
        with Database() as (db, sql):
            if not self.exists():
                sql.execute(
                    "INSERT INTO languages (user_id, language_code) VALUES (?, ?)", 
                    (self.user_id, language_code)
                )
                
            else:
                sql.execute(
                    "UPDATE languages SET language_code = ? WHERE user_id = ?", 
                    (language_code, self.user_id)
                )
            db.commit()


class Admins:
    def __init__(self, user_id, status):
        self.user_id = user_id
        self.status = status

    def is_admin(self, status) -> bool:
        with Database() as (db, sql):
            sql.execute("SELECT * FROM admins WHERE user_id = ? AND status = ?", (self.user_id, status,))
            return bool(sql.fetchone())
        
    def insert(self):
        with Database() as (db, sql):
            sql.execute(
                "INSERT INTO admins (user_id, status) VALUES (?, ?)",
                (self.user_id, self.status)
            )
            db.commit()

    def delete(self):
        with Database() as (db, sql):
            sql.execute("DELETE FROM admins WHERE user_id = ?", (self.user_id,))
            db.commit()


class AppSettings:
    def __init__(self, setting_key):
        self.setting_key = setting_key
        self.setting_value = None

    def get(self) -> str:
        with Database() as (db, sql):
            sql.execute("SELECT * FROM app_settings WHERE setting_key = ?", (self.setting_key,))
            row = sql.fetchone()
            if row:
                return row[1]
            return None
        
    def update(self, setting_value) -> None:
        with Database() as (db, sql):
            if not self.get():
                sql.execute(
                    "INSERT INTO app_settings (setting_key, setting_value) VALUES (?, ?)", 
                    (self.setting_key, setting_value)
                )
                
            else:
                sql.execute(
                    "UPDATE app_settings SET setting_value = ? WHERE setting_key = ?", 
                    (setting_value, self.setting_key)
                )
            db.commit()