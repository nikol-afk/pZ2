import hashlib
from datetime import datetime


# Базовий клас користувача
class User:
    def __init__(self, username, password, is_active=True):
        self.username = username
        self.password_hash = self.hash_password(password)
        self.is_active = is_active

    @staticmethod
    def hash_password(password):
        return hashlib.sha256(password.encode()).hexdigest()

    def verify_password(self, password):
        return self.password_hash == self.hash_password(password)


# Клас адміністратора
class Administrator(User):
    def __init__(self, username, password, permissions=None):
        super().__init__(username, password)
        self.permissions = permissions if permissions else []

    def add_permission(self, permission):
        if permission not in self.permissions:
            self.permissions.append(permission)

    def show_permissions(self):
        return self.permissions


# Клас звичайного користувача
class RegularUser(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.last_login = None

    def update_last_login(self):
        self.last_login = datetime.now()


# Клас гостя
class GuestUser(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.access_level = "limited"


# Клас контролю доступу
class AccessControl:
    def __init__(self):
        self.users = {}

    # Додавання користувача
    def add_user(self, user):
        if user.username in self.users:
            print("Користувач вже існує!")
            return False

        self.users[user.username] = user
        print(f"Користувача {user.username} успішно додано.")
        return True


    def authenticate_user(self, username, password):
        user = self.users.get(username)

        if user is None:
            print("Користувача не знайдено.")
            return None

        if not user.is_active:
            print("Обліковий запис неактивний.")
            return None

        if user.verify_password(password):
            print(f"Вітаємо, {username}! Авторизація успішна.")

            if isinstance(user, RegularUser):
                user.update_last_login()

            return user

        print("Неправильний пароль.")
        return None

if __name__ == "__main__":

    access_control = AccessControl()

    # Створення користувачів
    admin = Administrator(
        "admin",
        "admin123",
        ["manage_users", "delete_users", "view_reports"]
    )

    regular = RegularUser("student", "student123")

    guest = GuestUser("guest", "guest123")

    # Додавання користувачів
    access_control.add_user(admin)
    access_control.add_user(regular)
    access_control.add_user(guest)

    print("\n--- Аутентифікація ---")

    # Перевірка адміністратора
    authenticated_user = access_control.authenticate_user(
        "admin", "admin123"
    )

    if authenticated_user:
        print("Роль: Адміністратор")
        print("Дозволи:", authenticated_user.show_permissions())

    # Перевірка звичайного користувача
    authenticated_user = access_control.authenticate_user(
        "student", "student123"
    )

    if authenticated_user:
        print("Роль: Звичайний користувач")
        print("Останній вхід:", authenticated_user.last_login)

    # Перевірка гостя
    authenticated_user = access_control.authenticate_user(
        "guest", "guest123"
    )

    if authenticated_user:
        print("Роль: Гість")
        print("Рівень доступу:", authenticated_user.access_level)

    # Перевірка неправильного пароля
    access_control.authenticate_user("admin", "wrong_password")


    access_control.authenticate_user("unknown", "12345")
