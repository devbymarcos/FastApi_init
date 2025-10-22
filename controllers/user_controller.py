from models.user_model import User

def get_all_users():
    return [
        User(id=1, name="Marcos Lopes"),
        User(id=2, name="Diego Silva")
    ]

def get_user_by_id(user_id: int):
    return User(id=user_id, name=f"Usuário {user_id}")
