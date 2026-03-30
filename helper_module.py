def translate(key, lang="uk"):
    texts = {
        "uk": {
            "language": "Мова: Українська",
            "input_amount": "Введіть суму вкладу (грн): ",
            "input_term": "Введіть строк договору (лет): ",
            "input_lang": "Введіть мову інтерфейсу: ",
            "saved": "Дані збережено в файл MyData.json",
            "deposit_line": "Сума вкладу {amount} грн на {term} рік під {rate}% річних.",
            "monthly": "Сума щомісячних виплат: {payment} грн."
        },
        "en": {
            "language": "Language: English",
            "input_amount": "Enter deposit amount (UAH): ",
            "input_term": "Enter contract term (years): ",
            "input_lang": "Enter interface language: ",
            "saved": "Data saved to file MyData.json",
            "deposit_line": "Deposit amount {amount} UAH for {term} year at {rate}% annual interest.",
            "monthly": "Monthly payment amount: {payment} UAH."
        }
    }

    if lang not in texts:
        lang = "uk"

    return texts[lang][key]


def get_interest_rate(term):
    if 0.5 <= term < 1:
        return 6
    elif term >= 1:
        return 8
    return 0


def calculate_monthly_payment(amount, term):
    rate = get_interest_rate(term)
    payment = amount * rate / 100 / 12
    return rate, payment