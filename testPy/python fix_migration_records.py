# Tạo file fix_migration_records.py
import sqlite3

conn = sqlite3.connect('db.sqlite3')
cursor = conn.cursor()

print("=== FIXING MIGRATION RECORDS ===")

# Xóa migration records của consumer và staff
cursor.execute("DELETE FROM django_migrations WHERE app IN ('consumer', 'staff')")
deleted = cursor.rowcount
print(f"Deleted {deleted} migration records")

# Commit changes
conn.commit()

# Kiểm tra lại
cursor.execute("SELECT * FROM django_migrations WHERE app IN ('consumer', 'staff')")
remaining = cursor.fetchall()
print(f"Remaining records: {len(remaining)}")

conn.close()
print("\nNow run: python manage.py migrate")