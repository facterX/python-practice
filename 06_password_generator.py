import secrets
import string

LOWER = string.ascii_lowercase
UPPER = string.ascii_uppercase 
DIGITS = string.digits
SYMBOLS = "!@#$%&*?-_"

def input_length():

    """パスワードの長さを入力してもらう。失敗したら None を返す"""
    text = input("パスワードの長さ(8~64):  ")
    try:
        length = int(text)
    except ValueError:
        print("エラー：整数を入力してください。")
        return None

    if length <8 or length > 64:
        print("エラー： 8 〜 64 の範囲で入力して下さい")
        return None
        
    return length

def ask_yes_no(question):
    """y / n で答える質問。y なら True、それ以外は Flase を返す"""
    answer = input(f"{question} (y/n): ")
    return answer.lower() == "y"

def generate_password(length, use_upper, use_digits, use_symbols):
    """条件に合うパスワードを作って返す"""
    chars = LOWER
    if use_upper:
        chars = UPPER
    if use_digits:
        chars += DIGITS
    if use_symbols:
        chars += SYMBOLS

    password = ""
    for _ in range(length):
        password += secrets.choice(chars)

    return password

def main():
    print("=== パスワード生成ツール ===")

    while True:
        print("\nq を入力すると終了、それ以外はEnterで開始")
        if input("> ") == "q":
            print("終了します")
            break
        
        length = input_length()
        if length is None:
            continue

        use_upper = ask_yes_no("大文字を使う？")
        use_digits = ask_yes_no("数字を使う？")
        use_symbols = ask_yes_no("記号を使う？")

        password = generate_password(length, use_upper, use_digits, use_symbols)

        print(f"\n生成されたパスワード： {password}")

main()
