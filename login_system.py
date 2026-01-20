import time


def create_account():
    """Создание новой учетной записи"""
    print("=== СОЗДАНИЕ НОВОЙ УЧЕТНОЙ ЗАПИСИ ===")
    print("=" * 40)

    # Создание логина
    while True:
        username = input("Придумайте логин: ").strip()

        if not username:
            print("Ошибка: Логин не может быть пустым!")
            continue

        if len(username) < 3:
            print("Ошибка: Логин должен быть не менее 3 символов")
            continue

        print(f"✓ Логин '{username}' принят")
        break

    # Создание пароля
    while True:
        print("\n" + "=" * 40)
        print("ТРЕБОВАНИЯ К ПАРОЛЮ:")
        print("1. Минимум 8 символов")
        print("2. Хотя бы одна заглавная буква (A-Z)")
        print("3. Хотя бы одна цифра (0-9)")
        print("=" * 40)

        password = input("Придумайте пароль: ")

        # Проверка пароля
        errors = []

        # Проверка длины
        if len(password) < 8:
            errors.append("❌ Пароль должен содержать минимум 8 символов")

        # Проверка заглавной буквы
        has_uppercase = False
        for char in password:
            if char.isupper():
                has_uppercase = True
                break

        if not has_uppercase:
            errors.append("❌ Пароль должен содержать хотя бы одну заглавную букву")

        # Проверка цифры
        has_digit = False
        for char in password:
            if char.isdigit():
                has_digit = True
                break

        if not has_digit:
            errors.append("❌ Пароль должен содержать хотя бы одну цифру")

        # Вывод ошибок или продолжение
        if errors:
            print("\nОШИБКИ В ПАРОЛЕ:")
            for error in errors:
                print(error)
            print("\nПопробуйте еще раз...")
        else:
            # Подтверждение пароля
            print("\n✓ Пароль соответствует требованиям!")
            password_confirm = input("Повторите пароль для подтверждения: ")

            if password == password_confirm:
                print("\n" + "=" * 40)
                print("✓ УЧЕТНАЯ ЗАПИСЬ УСПЕШНО СОЗДАНА!")
                print(f"Логин: {username}")
                print("Пароль: ****")
                print("=" * 40)
                return username, password
            else:
                print("\n❌ Пароли не совпадают! Начните заново.\n")
                return create_account()


def login_system(username, password):
    """Система входа с защитой от перебора"""
    max_attempts = 3
    attempts = 0

    print("\n" + "=" * 50)
    print("ВХОД В СИСТЕМУ")
    print("=" * 50)

    while True:
        if attempts >= max_attempts:
            print("\n" + "!" * 50)
            print("ДОСТУП ЗАБЛОКИРОВАН!")
            print("Слишком много неудачных попыток.")
            print("Ожидайте 10 секунд...")
            print("!" * 50)

            # Обратный отсчет
            for i in range(10, 0, -1):
                print(f"⏳ До разблокировки: {i} сек.", end='\r')
                time.sleep(1)

            print("\n✓ Доступ восстановлен! Попробуйте снова.")
            print("=" * 50)
            attempts = 0  # Сброс счетчика

        # Ввод данных
        print(f"\n[Попытка {attempts + 1} из {max_attempts}]")
        input_username = input("Введите логин: ").strip()
        input_password = input("Введите пароль: ")

        # Проверка
        if input_username == username and input_password == password:
            print("\n" + "✓" * 50)
            print("АВТОРИЗАЦИЯ ПРОЙДЕНА УСПЕШНО!")
            print(f"Добро пожаловать, {username}!")
            print("✓" * 50)
            return True
        else:
            attempts += 1
            print(f"\n❌ Неверный логин или пароль!")

            if attempts < max_attempts:
                print(f"Осталось попыток: {max_attempts - attempts}")


def main_menu():
    """Главное меню после входа"""
    print("\n" + "=" * 50)
    print("ГЛАВНОЕ МЕНЮ")
    print("=" * 50)

    while True:
        print("\nДоступные действия:")
        print("1. 📋 Просмотреть профиль")
        print("2. ⚙️  Изменить настройки")
        print("3. 🔒 Сменить пароль")
        print("4. 🚪 Выйти из системы")

        choice = input("\nВыберите действие (1-4): ").strip()

        if choice == "1":
            print("\n--- ПРОФИЛЬ ---")
            print("Имя пользователя: Пользователь")
            print("Роль: Администратор")
            print("Дата регистрации: 2024-01-01")
        elif choice == "2":
            print("\n--- НАСТРОЙКИ ---")
            print("1. Уведомления: Вкл")
            print("2. Язык: Русский")
            print("3. Тема: Темная")
        elif choice == "3":
            print("\n--- СМЕНА ПАРОЛЯ ---")
            print("Функция в разработке...")
        elif choice == "4":
            print("\nВыход из системы...")
            return False
        else:
            print("\n❌ Неверный выбор. Попробуйте снова.")

    return True


def main():
    """Основная функция программы"""
    print("=" * 60)
    print("СИСТЕМА АВТОРИЗАЦИИ")
    print("=" * 60)
    print("Создайте учетную запись для начала работы")
    print("-" * 60)

    # Создание учетной записи
    username, password = create_account()

    # Основной цикл программы
    while True:
        print("\n" + "=" * 60)
        print("1. Войти в систему")
        print("2. Выйти из программы")
        print("=" * 60)

        choice = input("Выберите действие (1 или 2): ").strip()

        if choice == "1":
            # Попытка входа
            if login_system(username, password):
                # Если вход успешен - показываем меню
                while main_menu():
                    pass  # Меню работает в своем цикле
        elif choice == "2":
            print("\n" + "=" * 60)
            print("Спасибо за использование системы!")
            print("Программа завершена.")
            print("=" * 60)
            break
        else:
            print("\n❌ Неверный выбор. Введите 1 или 2.")


if __name__ == "__main__":
    main()