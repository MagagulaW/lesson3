username = "admin"
password = "1234"

for attempt in range(3):
    user = input("Enter username: ")
    pwd = input("Enter password: ")

    if user == username and pwd == password:
        print("✅ Login successful!")
        break
    else:
        print("❌ Invalid credentials, try again.")
else:
    print("⚠️ Too many failed attempts. Access denied.")
