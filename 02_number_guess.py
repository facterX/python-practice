import random

def main():
    print("===数当てゲーム===")
    print("1から100までの数字を当ててください。")
    

    answer = random.randint(1, 100)     # コンピュータが応えを決める
    count = 0                           # 予想した回数
    
    while True:
        text =input("\n予想した数字：")

        try:
            guess = int(text)

        except ValueError:
            print("エラー：整数を入力してください。")
            continue

        count += 1      #　回数を1増やす

        if guess < answer:
            print("もっと大きいです")
        elif guess > answer:
            print("もっと小さいです") 
        else:
            print(f"正解です！{count}回目で当たりました。")
            break

main()