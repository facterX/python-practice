# 　変換の種類をまとめた辞書
# 　「名前」と「変換する関数」をセットで持たせる
def cm_to_inch(x):
    return x / 2.54


def inch_to_cm(x):
    return x * 2.54


def c_to_f(x):
    return x * 9 / 5 + 32


def f_to_c(x):
    return (x - 32) * 5 / 9


def kg_to_lb(x):
    return x * 2.20462


def lb_to_kg(x):
    return x / 2.20462


def km_to_mile(x):
    return x * 0.621371


def mile_to_km(x):
    return x / 0.621371


CONVERSIONS = {
    "1": ("cm → インチ", cm_to_inch, "cm", "インチ"),
    "2": ("インチ → cm", inch_to_cm, "インチ", "cm"),
    "3": ("°C → °F", c_to_f, "°C", "°F"),
    "4": ("°F → °C", f_to_c, "°F", "°C"),
    "5": ("kg → ポンド", kg_to_lb, "kg", "lb"),
    "6": ("ポンド → kg", lb_to_kg, "lb", "kg"),
    "7": ("km → マイル", km_to_mile, "km", "マイル"),
    "8": ("マイル → km", mile_to_km, "マイル", "km"),
}


def show_menu():
    print("\n--- 変換の種類 ---")
    for key, (name, func, from_unit, to_unit) in CONVERSIONS.items():
        print(f"{key}: {name}")
    print("q: 終了")


def input_number():
    """数字を入力してもらう。失敗したら None を返す"""
    text = input("変換する値： ")
    try:
        return float(text)
    except ValueError:
        print("エラー：数値を入力してください。")
        return None


def main():
    print("=== 単位変換ツール ===")

    while True:
        show_menu()
        choice = input("変換の種類を選んでください（番号を入力）： ")

        if choice == "q":
            print("終了します。")
            break

        if choice not in CONVERSIONS:
            print("エラー：無効な選択です。")
            continue

        name, func, from_unit, to_unit = CONVERSIONS[choice]

        value = input_number()
        if value is None:
            continue

        result = func(value)
        print(f"{value} {from_unit} = {result:.2f} {to_unit}")


main()
