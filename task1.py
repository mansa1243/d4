# Step 1: Create dictionary with 3 contacts
contacts = {
    "Manasa": "9876543210",
    "jayanthi": "9123456780",
    "Anu": "9988776655"
}

# Step 2: Add a new contact
contacts["Kiran"] = "9000011111"

# Step 3: Update an existing contact
contacts["jayanthi"] = "9555555555"

# Step 4: Safe access using .get()
print("Safe Lookups:")
print("Manasa ->", contacts.get("Manasa"))
print("David ->", contacts.get("David", "Contact not found"))

# Step 5: Iterate and print all contacts
print("\nContact List:")
for name, phone in contacts.items():
    print(f"Contact: {name} | Phone: {phone}")
