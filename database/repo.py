from database.connection import get_supabase_client


# --- Accounts (CRUD only) ---

def create_account(name, initial_balance=0.0):
    supabase = get_supabase_client()
    supabase.table("accounts").insert(
        {"name": name, "balance": initial_balance}
    ).execute()
    return name


# def get_account_by_id(account_id):
#     supabase = get_supabase_client()
#     res = (
#         supabase.table("accounts")
#         .select("id, name, balance, created_at")
#         .eq("id", account_id)
#         .limit(1)
#         .execute()
#     )
#     return res.data[0] if res.data else None


def accounts_data():
    supabase = get_supabase_client()
    res = (
        supabase.table("accounts")
        .select("id, name , balance ")
        .order("id", desc=False)
        .execute()
    )
    return res.data or []


# def get_balance(account):
#     supabase = get_supabase_client()
#     res = (
#         supabase.table("accounts")
#         .select("balance")
#         .eq("name", account)
#         .limit(1)
#         .execute()
#     )
#     if not res.data:
#         raise LookupError(f"Account {account} not found.")
#     return res.data[0]["balance"]


def update_balance(account_id, new_balance):
    supabase = get_supabase_client()
    res = (
        supabase.table("accounts")
        .update({"balance": new_balance})
        .eq("id", account_id)
        .execute()
    )
    return len(res.data) if res.data else 0


# def delete_account(account_id):
#     supabase = get_supabase_client()
#     res = (
#         supabase.table("accounts")
#         .delete()
#         .eq("id", account_id)
#         .execute()
#     )
#     return len(res.data) if res.data else 0


# --- Transactions (CRUD only) ---

def add_transaction(account_id, type, amount):
    supabase = get_supabase_client()
    res = (
        supabase.table("transactions")
        .insert(
            {
                "account_id": account_id,
                "type": type,
                "amount": amount,
            }
        )
        .execute()
    )
    return int(res.data[0]["id"]) if res.data else 0


def full_list_transactions():
    supabase = get_supabase_client()
    res = (
        supabase.table("transactions")
        .select("id, account_id, type, amount, created_at")
        .order("created_at", desc=True)
        .execute()
    )
    return res.data or []

# def list_transactions_by_account(account_id):
#     supabase = get_supabase_client()
#     res = (
#         supabase.table("transactions")
#         .select("id, account_id, tx_type, amount, created_at")
#         .eq("account_id", account_id)
#         .order("id", desc=True)
#         .execute()
#     )
#     return res.data or []