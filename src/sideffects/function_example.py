import requests


def fetch_user_data(user_id):
    response = requests.get(f"https://api.example.com/users/{user_id}")
    response.raise_for_status()
    return response.json()


def get_user_names(user_ids):
    names = []
    for user_id in user_ids:
        user_data = fetch_user_data(user_id)
        names.append(user_data.get("name", "Unknown"))
    return names
