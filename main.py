import requests


def greet_user(name: str) -> None:
    print(f"Привет, {name}!")


def analyze_numbers(numbers: list[int]) -> None:
    total = sum(numbers)
    average = total / len(numbers)
    print("\nАнализ чисел:")
    print("Список:", numbers)
    print("Сумма:", total)
    print("Среднее:", average)
    print("Максимум:", max(numbers))
    print("Минимум:", min(numbers))


def filter_adults(users: list[dict]) -> list[dict]:
    adults = []
    for user in users:
        if user["age"] >= 18:
            adults.append(user)
    return adults


def fetch_user_from_api(user_id: int) -> None:
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()

        print("\nДанные из API:")
        print("Имя:", data["name"])
        print("Email:", data["email"])
        print("Город:", data["address"]["city"])

    except requests.exceptions.RequestException as error:
        print("\nОшибка при запросе к API:")
        print(error)


def main():
    name = input("Введите ваше имя: ").strip()
    greet_user(name)

    numbers = [5, 12, 7, 20, 3]
    analyze_numbers(numbers)

    users = [
        {"name": "Алексей", "age": 17},
        {"name": "Мария", "age": 22},
        {"name": "Иван", "age": 30},
        {"name": "Оля", "age": 15},
    ]

    adults = filter_adults(users)

    print("\nПользователи старше 18:")
    for user in adults:
        print(f'{user["name"]} - {user["age"]} лет')

    user_id = input("\nВведите ID пользователя для запроса к API (1-10): ").strip()

    try:
        user_id = int(user_id)
        fetch_user_from_api(user_id)
    except ValueError:
        print("Ошибка: ID должен быть числом.")


if __name__ == "__main__":
    main()