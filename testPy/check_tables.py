import sqlite3
import os


def check_tables():
    if not os.path.exists('db.sqlite3'):
        print("Database does not exist!")
        return

    conn = sqlite3.connect('db.sqlite3')
    cursor = conn.cursor()

    # Get all tables
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
    tables = cursor.fetchall()

    print("Existing tables:")
    for table in tables:
        print(f"  - {table[0]}")

    # Check specific tables
    expected_tables = ['consumer_consumer', 'staff_admin', 'products_product']
    print("\nChecking expected tables:")
    for table in expected_tables:
        cursor.execute(f"SELECT name FROM sqlite_master WHERE type='table' AND name='{table}'")
        exists = cursor.fetchone()
        print(f"  - {table}: {'✓ EXISTS' if exists else '✗ NOT FOUND'}")

    # Check django_migrations table
    print("\nChecking django_migrations table:")
    cursor.execute("SELECT * FROM django_migrations WHERE app IN ('consumer', 'staff', 'products')")
    migrations = cursor.fetchall()
    print(f"Found {len(migrations)} migration records")
    for mig in migrations:
        print(f"  - {mig}")

    conn.close()


if __name__ == "__main__":
    check_tables()