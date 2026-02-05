raw_logs = ["ID01", "ID02", "ID01", "ID05", "ID02", "ID08", "ID01"]

print("Raw Logs:", raw_logs)


unique_users = set(raw_logs)

print("\nUnique Users Set:", unique_users)

is_present = "ID05" in unique_users
print("\nIs 'ID05' present?", is_present)


print("\nCount Comparison:")
print("Total log entries:", len(raw_logs))
print("Unique users count:", len(unique_users))