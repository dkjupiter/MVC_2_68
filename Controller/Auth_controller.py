from Model.Database import load_users

# controller functions for authentication
def login(username, password):
    # check username and password
    users = load_users()
    for u in users:
        if u["username"] == username and u["password"] == password:
            return {"username": username, "role": u["role"]}
    return None
