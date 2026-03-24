# PDPONPREM-3: User Registration Module

def validate_email(email):
    if "@" in email and "." in email:
        return True
    return False

def register_user(name, email):
    if not validate_email(email):
        print(f"Error: {email} is not a valid email address!")
        return None
    
    user = {
        "name": name,
        "email": email
    }
    print(f"Welcome {user['name']}! You have been registered with {user['email']}")
    return user

# Testing the function
if __name__ == "__main__":
    register_user("Chandu", "chandu@example.com")   # valid
    register_user("Test", "invalidemail")            # invalid