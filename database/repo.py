from database.connection import get_connection


# --- Accounts (CRUD only) ---

def create_account(owner_name, initial_balance=0.0):
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO accounts (owner_name, balance) VALUES (?, ?)",
            (owner_name, initial_balance),
        )
        return int(cursor.lastrowid)


def get_account_by_id(account_id):
    with get_connection() as conn:
        row = conn.execute(
            """
            SELECT id, owner_name, balance, created_at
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
            SELECT id, owner_name, balance, created_at
            FROM accounts
            ORDER BY id ASC
            """
        ).fetchall()
        return [dict(row) for row in rows]


def update_account_balance(account_id, new_balance):
    with get_connection() as conn:
        cursor = conn.execute(
            "UPDATE accounts SET balance = ? WHERE id = ?",
            (new_balance, account_id),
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