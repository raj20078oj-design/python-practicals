roles = {
    "admin": ["add", "delete", "view"],
    "user": ["view"]
}

role = input("Enter role (admin/user): ")
action = input("Enter action (add/delete/view): ")

if role in roles and action in roles[role]:
    print("Permission granted")
else:
    print("Permission denied")
