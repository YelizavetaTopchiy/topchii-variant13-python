import json
from helper_module import translate, calculate_monthly_payment

FILE_NAME = "MyData.json"


def read_data():
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            data = json.load(file)

        amount = float(data["amount"])
        term = float(data["term"])
        lang = data.get("lang", "uk").strip().lower()

        if amount <= 0 or term < 0:
            raise ValueError

        return amount, term, lang

    except (FileNotFoundError, ValueError, KeyError, json.JSONDecodeError):
        return None


def save_data(amount, term, lang):
    data = {
        "amount": amount,
        "term": term,
        "lang": lang
    }

    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


def format_number(value):
    if float(value).is_integer():
        return str(int(value))
    return str(value)


def main():
    data = read_data()

    if data is None:
        amount = float(input("Введіть суму вкладу (грн): "))
        term = float(input("Введіть строк договору (лет): "))
        lang = input("Введіть мову інтерфейсу: ").strip().lower()

        save_data(amount, term, lang)
        print("Дані збережено в файл MyData.json")
        return

    amount, term, lang = data

    if lang not in ["uk", "en"]:
        lang = "uk"

    rate, payment = calculate_monthly_payment(amount, term)

    print(translate("language", lang))
    print(
        translate("deposit_line", lang).format(
            amount=format_number(amount),
            term=format_number(term),
            rate=rate
        )
    )
    print(
        translate("monthly", lang).format(
            payment=format_number(payment)
        )
    )


if __name__ == "__main__":
    main()