# PDPONPREM-3: User Registration Module

def register_user(name, email):
    user = {
        "name": name,
        "email": email
    }
    print(f"Welcome {user['name']}! You have been registered with {user['email']}")
    return user

# Testing the function
if __name__ == "__main__":
    register_user("Chandu", "chandu.devineni@hsbc.com")