from database.init_db import init_db
from database import repo


def run_smoke_test():
    init_db()

    # 1. Create accounts
    alice_id = repo.create_account("Alice", 500.0)
    bob_id = repo.create_account("Bob", 200.0)
    print("Created accounts:", alice_id, bob_id)

    # 2. Read accounts
    print("Alice:", repo.get_account_by_id(alice_id))
    print("All accounts:", repo.list_accounts())

    # 3. Update balance & add transactions
    repo.update_account_balance(alice_id, 450.0)
    repo.add_transaction(alice_id, "withdraw", 50.0)

    repo.update_account_balance(bob_id, 250.0)
    repo.add_transaction(bob_id, "deposit", 50.0)

    print("Alice transactions:", repo.list_transactions_by_account(alice_id))
    print("Bob transactions:", repo.list_transactions_by_account(bob_id))

    # 4. Delete test accounts (cascades transactions via FOREIGN KEY)
    print("Deleted Bob rows:", repo.delete_account(bob_id))
    print("Deleted Alice rows:", repo.delete_account(alice_id))


if __name__ == "__main__":
    run_smoke_test()