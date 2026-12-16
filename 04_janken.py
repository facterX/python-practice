import random

HANDS = {"1": "グー", "2": "チョキ", "3": "パー"}


def judge(player, computer):
    """勝敗を判定する。win / lose / draw を返す"""
    if player == computer:
        return "draw"

    # プレイヤーが勝つ組み合わせ
    if (
        (player == "グー" and computer == "チョキ")
        or (player == "チョキ" and computer == "パー")
        or (player == "パー" and computer == "グー")
    ):
        return "win"

    return "lose"


def main():
    print("=== じゃんけんゲーム ===")

    win = 0
    lose = 0
    draw = 0

    while True:
        print("\n1: グー 2: チョキ 3: パー q: 終了")
        choice = input("手を選んで下さい： ")

        if choice == "q":
            break

        if choice not in HANDS:
            print("エラー:1、2、3、q のどれかを入力して下さい")
            continue

        player = HANDS[choice]

        computer = random.choice(list(HANDS.values()))

        print(f"あなた： {player} / コンピュータ： {computer}")

        result = judge(player, computer)

        if result == "win":
            print("あなたの勝ち！")
            win += 1

        elif result == "lose":
            print("あなたの負け...")
            lose += 1

        else:
            print("あいこです")
            draw += 1

    print("\n--- 結果 ---")
    print(f"{win}勝 {lose}敗 {draw}分け")


main()
