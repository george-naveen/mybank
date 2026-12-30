from database.connection import get_connection


# --- Accounts (CRUD only) ---

def create_account(name, initial_balance=0.0):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO accounts ( name, balance) VALUES (?, ?)",
            (name, initial_balance),
        )
        return name


def get_account_by_id(account_id):
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT id, name, balance, created_at
            FROM accounts
            WHERE id = ?
            """,
            (account_id,),
        ).fetchone()
        return dict(row) if row else None


def list_accounts():
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT  id , name from accounts
            ORDER BY id ASC
            """
        ).fetchall()
        return [dict(x) for x in rows]

#c    
def get_balance(account):
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT balance FROM accounts WHERE name = ?
            """,
            (account,),
        ).fetchone()
        if row is None:
            raise LookupError(f"Account {account} not found.")
        return row["balance"]



def update_balance(account, new_balance):
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE accounts SET balance = ? WHERE name = ?",
            (new_balance, account),
        )
        return cursor.rowcount


def delete_account(account_id):
    with get_connection() as conn:
        cursor = conn.execute(
            "DELETE FROM accounts WHERE id = ?",
            (account_id,),
        )
        return cursor.rowcount


# --- Transactions (CRUD only) ---

def add_transaction(account_id, tx_type, amount):
    with get_connection() as conn:
        cursor = conn.execute(
            """
            INSERT INTO transactions (account_id, tx_type, amount)
            VALUES (?, ?, ?)
            """,
            (account_id, tx_type, amount),
        )
        return int(cursor.lastrowid)


def list_transactions_by_account(account_id):
    with get_connection() as conn:
        rows = conn.execute(
            """
            SELECT id, account_id, tx_type, amount, created_at
            FROM transactions
            WHERE account_id = ?
            ORDER BY id DESC
            """,
            (account_id,),
        ).fetchall()
        return [dict(row) for row in rows]