import random
from datetime import datetime
from models import Expense


def get_user_expenses():
    expenses = []

    while True:
        try:
            amount = float(input("Harcama miktarı (Çıkmak için 0): "))

            if amount == 0:
                break

            category = input("Kategori: ")
            expense = Expense(amount, category)
            expenses.append(expense)

        except ValueError:
            print("Geçersiz değer girdin.")

    return expenses


def generate_random_notification():
    messages = [
        "Bütçene dikkat et!",
        "Bugün fazla harcadın.",
        "Tasarruf zamanı!",
        "Harcamaların kontrol altında."
    ]

    message = random.choice(messages)
    now = datetime.now()

    return f"[{now.strftime('%Y-%m-%d %H:%M:%S')}] {message}"