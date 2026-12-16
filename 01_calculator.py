def calculate(a, op, b):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ValueError("エラー：0で割ることはできません")
        return a / b
    else:
        raise ValueError(
            "エラー：対応していない演算子です. Please use '+', '-', '*', or '/'."
        )


def main():

    print("===電卓アプリ===")
    print("終了するにはqを入力して下さい")

    while True:
        first = input("\n1つ目の数字：")
        if first == "q":
            print("終了します。")
            break

        op = input("演算子 (+, -, *, /)：")
        second = input("2つ目の数字：")

        try:
            a = float(first)
            b = float(second)

        except ValueError:
            print("エラー：無効な入力です。数値を入力してください。")
            continue

        try:
            result = calculate(a, op, b)
        except ValueError as e:
            print(e)
            continue

        print(f"結果: {result}")


main()
