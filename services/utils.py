def find_user(data, name):
    return next((u for u in data["users"] if u["name"] == name), None)


def find_project(user, title):
    return next((p for p in user["projects"] if p["title"] == title), None)